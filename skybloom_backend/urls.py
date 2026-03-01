from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from products.views import ProductViewSet  # ✅ Make sure this import now works
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse

def home(request):
    return JsonResponse({"message": "🌸 Welcome to the SkyBloom API! Use /api/products/ to view all products."})


# Create router for ProductViewSet
router = routers.DefaultRouter()
router.register(r'products', ProductViewSet)

urlpatterns = [
     path('', home),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),  # ✅ Important
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
