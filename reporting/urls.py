from django.urls import include, path
from rest_framework.routers import DefaultRouter

from reporting import views


router = DefaultRouter()
router.register('orders',views.OrderViewSet,basename='orders')
router.register('categories',views.CategoryViewSet,basename='categories')
router.register('customers',views.CustomerViewSet,basename='customers')
router.register('suppliers',views.SupplierViewSet,basename='suppliers')
router.register('products',views.ProductViewSet,basename='products')


urlpatterns = [
    
    path('',include(router.urls))
]
