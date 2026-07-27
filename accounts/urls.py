from django.urls import path
from . import views



urlpatterns = [
    path('login/',views.loginUser,name='login'),
    path('register/',views.register,name='register'),
    path('logout/',views.logoutUser,name='logout'),
    path('',views.user_account,name='account'),
    path('update-profile/',views.update_profile,name='update-profile'),
    path('profile/<str:pk>/',views.profile,name='profile'),
    path('search/',views.search,name='search'),
    path('create-friend-request/<str:pk>/',views.send_friend_request,name='send-friend-request'),
    path('accept-friend-request/<str:pk>/',views.accept_friend_request,name='accept-friend-request'),
    path('reject-friend-request/<str:pk>/',views.reject_friend_request,name='reject-friend-request'),
    path('photos/',views.photo_list,name='photos'),
    path('create-photo/',views.create_photo,name='create-photo'),
    path('friends/',views.friends_page,name='friends'),
]