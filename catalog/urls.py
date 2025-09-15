from django.urls import path
from .views import catalog_view, phone_view

urlpatterns = [
    path("", catalog_view, name="catalog"),
    path("<slug:slug>/", phone_view, name="phone_detail"),
]
