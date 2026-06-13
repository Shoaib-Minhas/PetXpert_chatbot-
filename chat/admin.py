from django.contrib import admin
from .models import Session, Message, Diagnosis, Treatment


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ("id_short", "user_email", "status", "updated_at")
    list_filter = ("status", "created_at")
    search_fields = ("user__email", "pet_name", "pet_breed")
    readonly_fields = ("id", "created_at", "updated_at")

    def id_short(self, obj):
        return obj.id.hex[:8]
    id_short.short_description = "ID"

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = "User"


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("id_short", "session_id_short", "role", "content_preview", "created_at")
    list_filter = ("role", "created_at")
    search_fields = ("content", "session__user__email")
    readonly_fields = ("id", "created_at")

    def id_short(self, obj):
        return obj.id.hex[:8]
    id_short.short_description = "ID"

    def session_id_short(self, obj):
        return obj.session_id.hex[:8]
    session_id_short.short_description = "Session"

    def content_preview(self, obj):
        return obj.content[:80] + ("..." if len(obj.content) > 80 else "")
    content_preview.short_description = "Content"


@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
    list_display = ("id_short", "session_id_short", "disease", "confidence_pct", "created_at")
    list_filter = ("disease", "created_at")
    search_fields = ("disease", "symptoms_summary", "session__user__email")
    readonly_fields = ("id", "created_at")

    def id_short(self, obj):
        return obj.id.hex[:8]
    id_short.short_description = "ID"

    def session_id_short(self, obj):
        return obj.session_id.hex[:8]
    session_id_short.short_description = "Session"

    def confidence_pct(self, obj):
        if obj.confidence is not None:
            return f"{obj.confidence * 100:.0f}%"
        return "—"
    confidence_pct.short_description = "Confidence"


@admin.register(Treatment)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = ("disease", "pet_type", "severity")
    list_filter = ("disease", "severity", "pet_type")
    search_fields = ("disease", "home_care", "medication")
