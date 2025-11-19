from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, CategoryViewSet, SockViewSet, CartViewSet

router = DefaultRouter()
router.register('users', UserViewSet, basename='users')
router.register('categories', CategoryViewSet)
router.register('socks', SockViewSet)
router.register('cart', CartViewSet, basename='cart')

urlpatterns = [ path('', include(router.urls)), ]
