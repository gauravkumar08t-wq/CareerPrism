from django.contrib import admin
from .models import Roadmap, RoadmapProgress


@admin.register(Roadmap)
class RoadmapAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "career",
        "timeline",
        "created_at",
    )

    search_fields = (
        "user__username",
        "career",
    )

    list_filter = (
        "career",
        "created_at",
    )

    ordering = ("-created_at",)


@admin.register(RoadmapProgress)
class RoadmapProgressAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "roadmap",
        "step_number",
        "week_number",
        "status",
        "completed_on",
    )

    list_filter = (
        "status",
    )

    ordering = (
        "roadmap",
        "step_number",
    )


