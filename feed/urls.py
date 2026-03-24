from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create/', views.create_post, name='create_post'),
    path('respond/<int:post_id>/', views.respond_post, name='respond_post'),
    path('fulfill/<int:post_id>/', views.mark_fulfilled, name='mark_fulfilled'),
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),
    path('notifications/read/', views.mark_notifications_read, name='mark_notifications_read'),
]