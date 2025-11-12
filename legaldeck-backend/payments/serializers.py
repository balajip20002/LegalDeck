from rest_framework import serializers
from .models import Payment
from accounts.serializers import UserSerializer

class PaymentSerializer(serializers.ModelSerializer):
    client_details = UserSerializer(source='client', read_only=True)
    
    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ('client', 'transaction_id', 'status', 'paid_at', 'created_at')

