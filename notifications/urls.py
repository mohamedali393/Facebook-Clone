from django.urls import path
from . import views



urlpatterns = [
    path('',views.notifications_page,name='notifications'),
    path('notification/<str:pk>/',views.notification_redirect,name='notification-redirect'),
]