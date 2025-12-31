from rest_framework.routers import DefaultRouter
from .views import RegisterViewSet, UserViewSet

router = DefaultRouter()
router.register(r"auth/register", RegisterViewSet, basename="register")
router.register(r"users", UserViewSet, basename="user")
urlpatterns = router.urls