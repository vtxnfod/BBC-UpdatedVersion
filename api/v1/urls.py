
#endpoint -> domen.uz/endpoint1/end2/end3...
#endpoint -> https://domen.uz/endpoint1/end2/end3...
#endpoint -> file://endpoint1/end2/end3...

from django.urls import path
from .views import TestView
from api.v1.crud.ctg import CategoryView
from api.v1.crud.cmnt import CommentView
from api.v1.crud.new import NewView

urlpatterns = [
    path('test/', TestView.as_view()),
    path('test/<int:pk>/', TestView.as_view()),
    
    path('ctg/', CategoryView.as_view()),
    path('ctg/<int:pk>/', CategoryView.as_view()),
    path('ctg_view/', CategoryView.as_view()),
    path('ctg_view/<int:pk>/', CategoryView.as_view()),
    
    path("comments/", CommentView.as_view()),
    path("comments/<int:pk>/", CommentView.as_view()),
    path("comments_view/", CommentView.as_view()),
    path("comments_view/<int:pk>/", CommentView.as_view()),
    
    path("news/", NewView.as_view()),
    path("news/<int:pk>/", NewView.as_view()),
    path("news_view/", NewView.as_view()),
    path("news_view/<int:pk>/", NewView.as_view()),
]
