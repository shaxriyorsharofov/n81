from django.urls import path
from .views import test, test1

urlpatterns = [
    path('test', test),
    path('test1', test1)
]
