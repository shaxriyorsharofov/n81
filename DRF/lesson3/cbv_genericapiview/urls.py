from django.urls import path
from .views import ProductListView, ProductCReateView, ProductDeleteView, ProductDetailView, ProductUpdateView


urlpatterns = [
    
    path('list/', ProductListView.as_view()),
    path('create/', ProductCReateView.as_view()),
    path('detail/<int:pk>', ProductDetailView.as_view()),
    path('delete/<int:pk>', ProductDeleteView.as_view()),
    path('update/<int:pk>', ProductUpdateView.as_view()),
    # path('list-create', ListCreateProductView.as_view()),
    # path('update-delete-detail/<int:pk>', UpdateDeleteDetailProductView.as_view()),
]