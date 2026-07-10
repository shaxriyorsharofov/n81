from django.urls import path
from .views import ListCreateProductViev, UpdateDetailDeleteView


urlpatterns = [
    path('create', ListCreateProductViev.as_view()),
    path('delete-update-detail/<int:pk>', UpdateDetailDeleteView.as_view()),
]
