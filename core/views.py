from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import (UserListSerializer, CategorySerializer, SockSerializer,
                          CartSerializer, CartItemSerializer)
from .models import Category, Sock, Cart, CartItem
from .permissions import IsAdminOrReadOnly

class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all().order_by('id')
    serializer_class = UserListSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def make_admin(self, request, pk=None):
        if not request.user.is_superuser:
            return Response({"detail":"Only superadmin."}, status=403)
        u = self.get_object()
        u.is_staff = True
        u.save()
        return Response({"detail": f"{u.username} promoted to admin"})

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('id')
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]

#Носки
class SockViewSet(viewsets.ModelViewSet):
    queryset = Sock.objects.all().order_by('id')
    serializer_class = SockSerializer
    permission_classes = [IsAdminOrReadOnly]

#Корзина
class CartViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user, checked_out=False)
        return Response(CartSerializer(cart).data)

    @action(detail=False, methods=['post'])
    def add(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user, checked_out=False)
        ser = CartItemSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        item, created = CartItem.objects.get_or_create(
            cart=cart, sock=ser.validated_data['sock'], defaults={'qty': ser.validated_data['qty']}
        )
        if not created:
            item.qty += ser.validated_data['qty']
            item.save()
        return Response(CartSerializer(cart).data)

    @action(detail=False, methods=['post'])
    def checkout(self, request):
        cart = Cart.objects.filter(user=request.user, checked_out=False).first()
        if not cart or not cart.items.exists():
            return Response({"detail":"Cart is empty"}, status=400)
        for it in cart.items.select_related('sock'):
            if it.qty > it.sock.stock:
                return Response({"detail": f"Not enough stock for {it.sock.name}"}, status=400)
        for it in cart.items.select_related('sock'):
            it.sock.stock -= it.qty
            it.sock.save()
        cart.checked_out = True
        cart.save()
        return Response({"detail":"Order placed!"})
