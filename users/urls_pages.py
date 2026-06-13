"""
Frontend page URL patterns for authentication.
"""
from django.urls import path
from . import views_pages

urlpatterns = [
    path("login/", views_pages.login_page, name="login_page"),
    path("register/", views_pages.register_page, name="register_page"),
    path("logout/", views_pages.logout_view, name="logout"),
]
