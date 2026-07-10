from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductCRUD

router = DefaultRouter()
router.register('products', ProductCRUD, basename='products')

urlpatterns = router.urls