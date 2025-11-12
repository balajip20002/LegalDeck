from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from .models import LawyerProfile
from .serializers import LawyerProfileSerializer, LawyerListSerializer

class LawyerProfileViewSet(viewsets.ModelViewSet):
    queryset = LawyerProfile.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['specialization', 'location', 'is_verified', 'is_available']
    search_fields = ['user__first_name', 'user__last_name', 'bio', 'specialization']
    ordering_fields = ['rating', 'hourly_rate', 'experience_years', 'created_at']
    ordering = ['-rating']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return LawyerListSerializer
        return LawyerProfileSerializer
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        specialization = request.query_params.get('specialization')
        location = request.query_params.get('location')
        min_rating = request.query_params.get('min_rating')
        max_rate = request.query_params.get('max_rate')
        
        queryset = self.filter_queryset(self.get_queryset())
        
        if min_rating:
            queryset = queryset.filter(rating__gte=float(min_rating))
        if max_rate:
            queryset = queryset.filter(hourly_rate__lte=float(max_rate))
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def create_profile(self, request, pk=None):
        if request.user.role != 'LAWYER':
            return Response({'error': 'Only lawyers can create profiles'}, 
                          status=status.HTTP_403_FORBIDDEN)
        
        serializer = LawyerProfileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

