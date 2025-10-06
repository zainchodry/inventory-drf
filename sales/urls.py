from rest_framework.routers import DefaultRouter
from .views import PurchaseViewSet, SaleViewSet



router = DefaultRouter()
router.register(r'purchases', PurchaseViewSet, basename='purchases')
router.register(r'sales', SaleViewSet, basename='sales')

urlpatterns = router.urls
