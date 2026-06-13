"""
Server-rendered pages for authentication.
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login as django_login, logout as django_logout
from django.contrib import messages
from django.views.decorators.http import require_http_methods


@require_http_methods(["GET", "POST"])
def login_page(request):
    """Login page — POST processes login, GET renders the form."""
    if request.user.is_authenticated:
        return redirect("chat_index")

    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        from django.contrib.auth import authenticate
        user = authenticate(request, email=email, password=password)
        if user is not None and user.is_active:
            django_login(request, user)
            next_url = request.GET.get("next", "")
            return redirect(next_url if next_url else "chat_index")
        messages.error(request, "Invalid email or password.")

    return render(request, "auth/login.html")


def logout_view(request):
    """Logout the user and redirect to login."""
    django_logout(request)
    return redirect("login_page")


@require_http_methods(["GET", "POST"])
def register_page(request):
    """Register page."""
    if request.user.is_authenticated:
        return redirect("chat_index")

    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        password_confirm = request.POST.get("password_confirm", "")
        display_name = request.POST.get("display_name", "").strip()

        errors = []
        if not email:
            errors.append("Email is required.")
        if len(password) < 8:
            errors.append("Password must be at least 8 characters.")
        if password != password_confirm:
            errors.append("Passwords do not match.")

        if not errors:
            from .models import User
            if User.objects.filter(email=email).exists():
                errors.append("A user with this email already exists.")
            else:
                user = User.objects.create_user(
                    email=email,
                    password=password,
                    display_name=display_name,
                )
                django_login(request, user)
                messages.success(request, "Account created successfully!")
                return redirect("chat_index")

        for error in errors:
            messages.error(request, error)

    return render(request, "auth/register.html")
