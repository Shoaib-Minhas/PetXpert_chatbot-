"""
Server-rendered chat page — the main application UI.
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from rest_framework_simplejwt.tokens import RefreshToken


@login_required
@require_http_methods(["GET"])
def chat_index(request):
    """Render the main chat interface page with JWT tokens for API auth."""
    refresh = RefreshToken.for_user(request.user)
    return render(request, "chat/index.html", {
        "user_email": request.user.email,
        "user_display_name": request.user.display_name or request.user.email,
        "jwt_access_token": str(refresh.access_token),
        "jwt_refresh_token": str(refresh),
    })
