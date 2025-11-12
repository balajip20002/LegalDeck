from django.urls import path
from . import views

urlpatterns = [
    path('generate-room/', views.generate_room_token, name='generate_room_token'),
]

