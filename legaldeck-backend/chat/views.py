from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from consultations.models import Consultation
import uuid

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def generate_room_token(request):
    consultation_id = request.data.get('consultation_id')
    
    try:
        consultation = Consultation.objects.get(id=consultation_id)
        
        # Verify user has access to this consultation
        if consultation.client != request.user and consultation.lawyer.user != request.user:
            return Response({'error': 'Permission denied'}, status=403)
        
        # Generate room token
        room_token = str(uuid.uuid4())
        consultation.meeting_link = f"ws://localhost:8000/ws/video-chat/{room_token}/"
        consultation.save()
        
        return Response({
            'room_token': room_token,
            'meeting_link': consultation.meeting_link
        })
    except Consultation.DoesNotExist:
        return Response({'error': 'Consultation not found'}, status=404)

