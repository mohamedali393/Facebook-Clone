from django.urls import path
from . import views


urlpatterns = [
    path('thread/<str:pk>/',views.thread_details,name='thread'),
    path('create-thread/<str:pk>/',views.create_thread,name='create-thread'),
    path('create-thread-marketplace/<str:pk>/',views.create_thread_marketplace,name='create-thread-marketplace'),
    path('my-threads/',views.threads_page,name='my-threads'),
]