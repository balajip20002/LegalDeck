from rest_framework import serializers
from .models import Document
from accounts.serializers import UserSerializer

class DocumentSerializer(serializers.ModelSerializer):
    uploaded_by_details = UserSerializer(source='uploaded_by', read_only=True)
    file = serializers.FileField(write_only=True, required=False)
    
    class Meta:
        model = Document
        fields = '__all__'
        read_only_fields = ('uploaded_by', 'encrypted_data', 'file_size', 'file_type', 'created_at', 'updated_at')
    
    def create(self, validated_data):
        file = validated_data.pop('file', None)
        if not file:
            raise serializers.ValidationError({'file': 'File is required'})
        
        validated_data['uploaded_by'] = self.context['request'].user
        validated_data['file_name'] = file.name
        validated_data['file_size'] = file.size
        validated_data['file_type'] = file.content_type
        
        file_content = file.read()
        document = Document(**validated_data)
        document.encrypted_data = document.encrypt_content(file_content)
        document.save()
        
        return document

class DocumentListSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Document
        fields = ('id', 'title', 'description', 'file_name', 'file_size', 
                  'file_type', 'uploaded_by_name', 'created_at')
    
    def get_uploaded_by_name(self, obj):
        return f"{obj.uploaded_by.first_name} {obj.uploaded_by.last_name}"

