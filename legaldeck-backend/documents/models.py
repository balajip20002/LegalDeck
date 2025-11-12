from django.db import models
from accounts.models import User
from consultations.models import Consultation
from cryptography.fernet import Fernet
from django.conf import settings
import base64
import hashlib

def get_encryption_key():
    key = settings.ENCRYPTION_KEY.encode()
    key_hash = hashlib.sha256(key).digest()
    return base64.urlsafe_b64encode(key_hash)

class Document(models.Model):
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE, related_name='documents', null=True, blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_documents')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file_name = models.CharField(max_length=255)
    file_size = models.BigIntegerField()
    file_type = models.CharField(max_length=100)
    encrypted_data = models.BinaryField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'documents'
        ordering = ['-created_at']
    
    def encrypt_content(self, content):
        f = Fernet(get_encryption_key())
        return f.encrypt(content)
    
    def decrypt_content(self):
        f = Fernet(get_encryption_key())
        return f.decrypt(self.encrypted_data)
    
    def __str__(self):
        return f"{self.title} - {self.uploaded_by.email}"

