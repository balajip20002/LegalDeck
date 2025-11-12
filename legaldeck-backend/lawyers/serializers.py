from rest_framework import serializers
from .models import LawyerProfile
from accounts.serializers import UserSerializer

class LawyerProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.IntegerField(write_only=True, required=False)
    
    class Meta:
        model = LawyerProfile
        fields = '__all__'
        read_only_fields = ('rating', 'total_reviews', 'created_at', 'updated_at')
    
    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)
        if user_id:
            from accounts.models import User
            validated_data['user'] = User.objects.get(id=user_id)
        return super().create(validated_data)

class LawyerListSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    email = serializers.SerializerMethodField()
    
    class Meta:
        model = LawyerProfile
        fields = ('id', 'name', 'email', 'specialization', 'experience_years', 
                  'hourly_rate', 'location', 'rating', 'total_reviews', 
                  'is_verified', 'is_available', 'bio')
    
    def get_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"
    
    def get_email(self, obj):
        return obj.user.email

