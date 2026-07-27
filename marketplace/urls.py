from django.urls import path
from . import views


urlpatterns = [
    path('',views.marketPlace,name='marketplaces'),
    path('create-market-place/',views.create_market_place,name='create-marketplace-item'),
    path('marketplace/<str:pk>/',views.marketplace_detail,name='marketplace'),
    path('update-marketplace/<str:pk>/',views.update_market_place,name='update-marketplace'),
    path('delete-marketplace/<str:pk>/',views.delete_marketplace,name='delete-marketplace'),
    path('my-marketplace-items/',views.my_marketplace_items,name='mymarketplace-items'),
]