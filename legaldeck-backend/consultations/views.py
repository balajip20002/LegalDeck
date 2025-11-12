from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Consultation
from .serializers import ConsultationSerializer, ConsultationListSerializer

class ConsultationViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'CLIENT':
            return Consultation.objects.filter(client=user)
        elif user.role == 'LAWYER':
            return Consultation.objects.filter(lawyer__user=user)
        return Consultation.objects.none()
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ConsultationListSerializer
        return ConsultationSerializer
    
    def perform_create(self, serializer):
        serializer.save(client=self.request.user)
    
    @action(detail=True, methods=['post'])
    def accept(self, request, pk=None):
        consultation = self.get_object()
        if consultation.lawyer.user != request.user:
            return Response({'error': 'Only the assigned lawyer can accept consultations'}, 
                          status=status.HTTP_403_FORBIDDEN)
        consultation.status = 'ACCEPTED'
        consultation.save()
        return Response(ConsultationSerializer(consultation).data)
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        consultation = self.get_object()
        if consultation.lawyer.user != request.user:
            return Response({'error': 'Only the assigned lawyer can reject consultations'}, 
                          status=status.HTTP_403_FORBIDDEN)
        consultation.status = 'REJECTED'
        consultation.save()
        return Response(ConsultationSerializer(consultation).data)
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        consultation = self.get_object()
        if consultation.lawyer.user != request.user:
            return Response({'error': 'Only the assigned lawyer can complete consultations'}, 
                          status=status.HTTP_403_FORBIDDEN)
        consultation.status = 'COMPLETED'
        consultation.save()
        return Response(ConsultationSerializer(consultation).data)
    
    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        queryset = self.get_queryset().filter(status__in=['PENDING', 'ACCEPTED'])
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

