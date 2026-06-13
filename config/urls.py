"""
Root URL configuration for VetAI.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),

    # API
    path("api/v1/", include("chat.urls")),
    path("api/v1/auth/", include("users.urls_api")),

    # Frontend pages
    path("", include("users.urls_pages")),
    path("", include("chat.urls_pages")),

    # Redirect /api/ to /api/v1/ for convenience
    path("api/", RedirectView.as_view(url="/api/v1/")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static("/uploads/", document_root=settings.UPLOAD_DIR)
