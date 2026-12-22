
#endpoint -> domen.uz/endpoint1/end2/end3...
#endpoint -> https://domen.uz/endpoint1/end2/end3...
#endpoint -> file://endpoint1/end2/end3...

from django.urls import path
from .views import TestView
from api.v1.crud.ctg import CategoryView

urlpatterns = [
    path('test/', TestView.as_view()),
    path('test/<int:pk>/', TestView.as_view()),
    
    path('ctg/', CategoryView.as_view()),
    path('ctg/<int:pk>/', CategoryView.as_view()),
    path('ctg_view/', CategoryView.as_view()),
    path('ctg_view/<int:pk>/', CategoryView.as_view()),
]
