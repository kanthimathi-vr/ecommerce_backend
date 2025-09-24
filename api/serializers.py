from rest_framework import serializers
from .models import Category, Product, Order, OrderItem
from django.contrib.auth.models import User

# User Registration Serializer
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

# Product Serializer
class ProductSerializer(serializers.ModelSerializer):
    category = serializers.CharField(source='category.name')

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'image', 'category']

# Order Item Serializer
class OrderItemSerializer(serializers.ModelSerializer):
    # This field expects a product ID from the frontend
    # The 'product' field is what your Django model uses
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())

    class Meta:
        model = OrderItem
        # The 'product' field is the foreign key, so it's all you need here.
        fields = ['product', 'quantity']
        # Don't include 'price' here, it's calculated on the backend
        
# Order Serializer
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'total_price', 'status', 'created_at', 'items']
        read_only_fields = ['user', 'total_price', 'status', 'created_at']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        
        # Manually pop the 'user' field if it exists in validated_data
        # This handles cases where user might be unexpectedly included in the data
        validated_data.pop('user', None)

        user = self.context['request'].user
        
        # Calculate the total price securely on the backend
        total_price = sum(item['product'].price * item['quantity'] for item in items_data)
        
        # Create the main order instance, passing the user manually
        order = Order.objects.create(user=user, total_price=total_price, **validated_data)
        
        # Create each order item
        for item_data in items_data:
            product = item_data['product']
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item_data['quantity'],
                price=product.price
            )
        return order