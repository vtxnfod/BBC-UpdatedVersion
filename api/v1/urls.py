from django.urls import path
from .views import TestView
from api.v1.crud.ctg import CategoryGenericView, CategoryViewSet
from api.v1.crud.cmnt import CommentGenericView, CommentViewSet
from api.v1.crud.new import NewGenericView, NewViewSet
from api.v1.crud.contact import ContactGenericView, ContactViewSet
from api.v1.crud.sub import SubscribeGenericView, SubscribeViewSet
from api.v1.crud.auth import LoginView, LogoutView, RegisterView

urlpatterns = [
    path('login/', LoginView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('register/', RegisterView.as_view),

    path('test/', TestView.as_view()),
    path('test/<int:pk>/', TestView.as_view()),

    path('ctg/', CategoryGenericView.as_view()),
    path('ctg/<int:pk>/', CategoryGenericView.as_view()),
    path('ctg_view/', CategoryViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('ctg_view/<int:pk>/', CategoryViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),

    path('comments/', CommentGenericView.as_view()),
    path('comments/<int:pk>/', CommentGenericView.as_view()),
    path('comments_view/', CommentViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('comments_view/<int:pk>/', CommentViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),

    path('news/', NewGenericView.as_view()),
    path('news/<int:pk>/', NewGenericView.as_view()),
    path('news_view/', NewViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('news_view/<int:pk>/', NewViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),

    path('contacts/', ContactGenericView.as_view()),
    path('contacts/<int:pk>/', ContactGenericView.as_view()),
    path('contacts_view/', ContactViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('contacts_view/<int:pk>/', ContactViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),
    
    path('subscriptions/', SubscribeGenericView.as_view()),
    path('subscriptions/<int:pk>/', SubscribeGenericView.as_view()),
    path('subscriptions_view/', SubscribeViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('subscriptions_view/<int:pk>/', SubscribeViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),
]
