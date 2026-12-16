from django.urls import path
from . import views
from SA.auth import views as auth_views


urlpatterns = [
        path('', views.index, name = 'main'),
        path('category/<slug:slug>/', views.category, name = 'category'),
        path('contact/', views.contact, name = 'contact'),
        path('view/<int:pk>/', views.view, name = 'view'),
        path('search/', views.search, name = 'search'),
        
        # ---------------------------------------------
        path("login/", auth_views.sign_in, name='login'),
        path("otp/", auth_views.otp, name='otp'),
        path("logout/", auth_views.sign_out, name='logout'),
        path("register/", auth_views.register, name='register'),
        
        # path('api/', views.first_api)
]









