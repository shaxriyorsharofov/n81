from django.urls import path
from .views import list_product, detail_product, create_product, update_product,\
    update_partial_product, delete_product, create_list_product, detail_delete_update

urlpatterns = [
    path('list/', list_product),
    path('detail/<int:pk>', detail_product),
    path('delete/<int:pk>', delete_product),
    path('update/<int:pk>', update_product),
    path('update-partial/<int:pk>', update_partial_product),
    path('create', create_product),
    
    
    path('create-list', create_list_product),
    path('detail-delete-update/<int:pk>', detail_delete_update)
]
