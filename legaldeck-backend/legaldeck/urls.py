from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="LegalDeck API",
      default_version='v1',
      description="Online Legal Consultation Platform API",
      terms_of_service="https://www.legaldeck.com/terms/",
      contact=openapi.Contact(email="contact@legaldeck.com"),
      license=openapi.License(name="BSD License"),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

@require_http_methods(["GET"])
def api_root(request):
    """API root endpoint providing information about available endpoints."""
    return JsonResponse({
        'name': 'LegalDeck API',
        'version': 'v1',
        'description': 'Online Legal Consultation Platform API',
        'endpoints': {
            'authentication': '/api/auth/',
            'lawyers': '/api/lawyers/',
            'consultations': '/api/consultations/',
            'documents': '/api/documents/',
            'payments': '/api/payments/',
            'chat': '/api/chat/',
            'admin': '/admin/',
            'swagger': '/swagger/',
            'redoc': '/redoc/',
        },
        'documentation': {
            'swagger': '/swagger/',
            'redoc': '/redoc/',
        }
    })

urlpatterns = [
    path('', api_root, name='api-root'),
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/lawyers/', include('lawyers.urls')),
    path('api/consultations/', include('consultations.urls')),
    path('api/documents/', include('documents.urls')),
    path('api/payments/', include('payments.urls')),
    path('api/chat/', include('chat.urls')),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

