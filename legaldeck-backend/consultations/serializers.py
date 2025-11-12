from rest_framework import serializers
from .models import Consultation
from lawyers.serializers import LawyerListSerializer
from accounts.serializers import UserSerializer

class ConsultationSerializer(serializers.ModelSerializer):
    client_details = UserSerializer(source='client', read_only=True)
    lawyer_details = LawyerListSerializer(source='lawyer', read_only=True)
    lawyer_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Consultation
        fields = '__all__'
        read_only_fields = ('client', 'status', 'created_at', 'updated_at')
    
    def create(self, validated_data):
        validated_data['client'] = self.context['request'].user
        return super().create(validated_data)

class ConsultationListSerializer(serializers.ModelSerializer):
    lawyer_name = serializers.SerializerMethodField()
    client_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Consultation
        fields = ('id', 'subject', 'scheduled_at', 'duration_minutes', 
                  'status', 'lawyer_name', 'client_name', 'created_at')
    
    def get_lawyer_name(self, obj):
        return f"{obj.lawyer.user.first_name} {obj.lawyer.user.last_name}"
    
    def get_client_name(self, obj):
        return f"{obj.client.first_name} {obj.client.last_name}"

