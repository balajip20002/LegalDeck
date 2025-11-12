from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.http import HttpResponse
from .models import Document
from .serializers import DocumentSerializer, DocumentListSerializer

class DocumentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        consultation_id = self.request.query_params.get('consultation_id')
        
        queryset = Document.objects.filter(uploaded_by=user)
        if consultation_id:
            queryset = queryset.filter(consultation_id=consultation_id)
        return queryset
    
    def get_serializer_class(self):
        if self.action == 'list':
            return DocumentListSerializer
        return DocumentSerializer
    
    def perform_create(self, serializer):
        serializer.save(uploaded_by=self.request.user)
    
    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        document = self.get_object()
        
        # Check permissions
        if document.uploaded_by != request.user:
            if document.consultation:
                if document.consultation.client != request.user and document.consultation.lawyer.user != request.user:
                    return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
            else:
                return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        try:
            decrypted_content = document.decrypt_content()
            response = HttpResponse(decrypted_content, content_type=document.file_type)
            response['Content-Disposition'] = f'attachment; filename="{document.file_name}"'
            return response
        except Exception as e:
            return Response({'error': 'Failed to decrypt file'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

