from rest_framework import viewsets, status, serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
import uuid
import qrcode
import io
import base64
from .models import Payment
from .serializers import PaymentSerializer
from consultations.models import Consultation

class PaymentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = PaymentSerializer
    
    def get_queryset(self):
        return Payment.objects.filter(client=self.request.user)
    
    def perform_create(self, serializer):
        consultation_id = self.request.data.get('consultation_id')
        try:
            consultation = Consultation.objects.get(id=consultation_id, client=self.request.user)
            amount = consultation.lawyer.hourly_rate * (consultation.duration_minutes / 60)
            
            transaction_id = str(uuid.uuid4())
            qr_data = f"LEGALDECK|{transaction_id}|{amount}|{consultation_id}"
            
            # Generate QR code
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(qr_data)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")
            
            buffer = io.BytesIO()
            img.save(buffer, format='PNG')
            qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()
            
            serializer.save(
                client=self.request.user,
                consultation=consultation,
                amount=amount,
                transaction_id=transaction_id,
                qr_code_data=qr_code_base64
            )
        except Consultation.DoesNotExist:
            raise serializers.ValidationError({'consultation_id': 'Consultation not found'})
    
    @action(detail=False, methods=['post'], url_path='qr')
    def generate_qr(self, request):
        """
        Generate QR code for payment.
        POST /api/payments/qr/
        Body: { "consultation_id": <id> }
        """
        consultation_id = request.data.get('consultation_id')
        
        if not consultation_id:
            return Response(
                {'error': 'consultation_id is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            consultation = Consultation.objects.get(
                id=consultation_id, 
                client=request.user
            )
            amount = float(consultation.lawyer.hourly_rate) * (consultation.duration_minutes / 60)
            
            transaction_id = str(uuid.uuid4())
            qr_data = f"LEGALDECK|{transaction_id}|{amount:.2f}|{consultation_id}"
            
            # Generate QR code
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(qr_data)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")
            
            buffer = io.BytesIO()
            img.save(buffer, format='PNG')
            qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()
            
            # Create or update payment record
            payment, created = Payment.objects.get_or_create(
                consultation=consultation,
                client=request.user,
                defaults={
                    'amount': amount,
                    'transaction_id': transaction_id,
                    'qr_code_data': qr_code_base64,
                    'status': 'PENDING'
                }
            )
            
            if not created:
                payment.transaction_id = transaction_id
                payment.qr_code_data = qr_code_base64
                payment.amount = amount
                payment.status = 'PENDING'
                payment.save()
            
            return Response({
                'qr_code': qr_code_base64,
                'transaction_id': transaction_id,
                'amount': str(amount),
                'consultation_id': consultation_id,
                'payment_id': payment.id,
                'qr_data': qr_data
            }, status=status.HTTP_200_OK)
            
        except Consultation.DoesNotExist:
            return Response(
                {'error': 'Consultation not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {'error': f'Failed to generate QR code: {str(e)}'}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'])
    def verify_payment(self, request, pk=None):
        payment = self.get_object()
        
        # Simulate payment verification
        payment.status = 'COMPLETED'
        from django.utils import timezone
        payment.paid_at = timezone.now()
        payment.save()
        
        return Response({
            'message': 'Payment verified successfully',
            'payment': PaymentSerializer(payment).data
        })

