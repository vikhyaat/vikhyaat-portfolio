from django.contrib import admin

from .models import (
    Certification,
    ContactMessage,
    EducationEntry,
    Profile,
    Project,
    Skill,
    SkillCategory,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'email')

    def has_add_permission(self, request):
        # Only allow adding a Profile if none exists yet (singleton).
        return not Profile.objects.exists()


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    inlines = [SkillInline]


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'featured', 'order', 'created_at')
    list_editable = ('featured', 'order')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'issuer', 'in_progress', 'date_earned', 'order')
    list_editable = ('order',)


@admin.register(EducationEntry)
class EducationEntryAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution', 'duration', 'order')
    list_editable = ('order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at', 'read')
    list_editable = ('read',)
    readonly_fields = ('name', 'email', 'message', 'created_at')
