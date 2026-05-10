from rest_framework.routers import DefaultRouter
from .views import MascotaViewSet, DuenoViewSet

router = DefaultRouter()

router.register(r'mascotas', MascotaViewSet)
router.register(r'duenos', DuenoViewSet)

urlpatterns = router.urls