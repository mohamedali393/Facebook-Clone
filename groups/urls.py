from django.urls import path
from . import views


urlpatterns = [
    path('groups/',views.group_list,name='groups'),
    path('create-group/',views.create_group,name='create-group'),
    path('group/<str:pk>/',views.group_detail,name='group'),
    path('edit-group/<str:pk>/',views.edit_group,name='edit-group'),
    path('group-requests/<str:pk>/',views.group_requests,name='group-requests'),
    path('join-group/<str:pk>/',views.join_group,name='join-group'),
    path('leave-group/<str:pk>/',views.leave_group,name='leave-group'),
    path('accept-join-request/<str:pk>/',views.accept_join_request,name='accept-group-request'),
    path('reject-join-request/<str:pk>/',views.reject_join_request,name='reject-group-request'),
    path('group-post-detail/<str:pk>/',views.group_post_detail,name='group-post-detail'),
    path('like-post-group/<str:pk>/',views.like_post_group,name='like-post-group'),
]