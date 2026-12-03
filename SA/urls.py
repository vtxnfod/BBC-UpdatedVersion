from django.urls import path
from . import views
urlpatterns = [
        path('', views.index, name = 'main'),
        path('category/<slug>/', views.category, name = 'category'),
        path('contact/', views.contact, name = 'contact'),
        path('view/', views.view, name = 'view'),
        path('search/', views.search, name = 'search'),
     ]









