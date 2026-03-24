from django.contrib import admin

# Register your models here.
from .models import Post, MedicalUpdate, Notification

@admin.register(MedicalUpdate)
class MedicalUpdateAdmin(admin.ModelAdmin):
    list_display = ['title', 'source', 'is_active', 'created_at']

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'notif_type', 'is_read', 'created_at']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['patient_name', 'blood_group', 'urgency', 'is_fulfilled', 'created_at']