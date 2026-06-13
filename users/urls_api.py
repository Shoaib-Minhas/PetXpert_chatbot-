"""
API URL patterns for authentication.
"""
from django.urls import path
from .views_api import RegisterView, LoginView, TokenRefreshViewCustom, UserProfileView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="api_register"),
    path("login/", LoginView.as_view(), name="api_login"),
    path("token/refresh/", TokenRefreshViewCustom.as_view(), name="api_token_refresh"),
    path("me/", UserProfileView.as_view(), name="api_user_profile"),
]
