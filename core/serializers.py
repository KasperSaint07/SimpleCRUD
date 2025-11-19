from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Sock, Cart, CartItem

class CategorySerializer(serializers.ModelSerializer):
    class Meta: model = Category; fields = ['id', 'name']

class SockSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), write_only=True, source='category'
    )
    class Meta: model = Sock; fields = ['id','name','price','stock','category','category_id']

class UserListSerializer(serializers.ModelSerializer):
    class Meta: model = User; fields = ['id','username','is_staff','is_superuser']

class CartItemSerializer(serializers.ModelSerializer):
    sock = SockSerializer(read_only=True)
    sock_id = serializers.PrimaryKeyRelatedField(
        queryset=Sock.objects.all(), write_only=True, source='sock'
    )
    class Meta: model = CartItem; fields = ['id','sock','sock_id','qty']

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    class Meta: model = Cart; fields = ['id','checked_out','created_at','items']
