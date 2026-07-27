from django.urls import path
from . import views



urlpatterns = [
    path('',views.index,name='index'),
    path('like-post/<str:pk>/',views.like_post,name='like-post'),
    path('post-detail/<str:pk>/',views.post_details,name='post-detail'),
    path('like-comment/<str:pk>/',views.LikeCommentView.as_view(),name='like-comment'),
    path('share-post/<str:pk>/',views.SharePostView.as_view(),name='share-post'),
    path('update-post/<str:pk>/',views.UpdatePostView.as_view(),name='update-post'),
    path('delete-post/<str:pk>/',views.DeletePostView.as_view(),name='delete-post'),
    path('create-story/',views.CreateStoryView.as_view(),name='create-story'),
    path('update-comment/<str:pk>/',views.UpdateCommentView.as_view(),name='update-comment'),
    path('delete-comment/<str:pk>/',views.DeleteCommentView.as_view(),name='delete-comment'),
]