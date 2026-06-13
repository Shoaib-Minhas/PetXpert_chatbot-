"""
Frontend page URL patterns for chat.
"""
from django.urls import path
from . import views_pages

urlpatterns = [
    path("", views_pages.chat_index, name="chat_index"),
]
