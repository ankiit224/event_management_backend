from rest_framework.routers import DefaultRouter
from .views import EventViewSet, RegistrationViewSet

router = DefaultRouter()
router.register('events', EventViewSet, basename='events')
router.register('registrations', RegistrationViewSet, basename='registrations')
urlpatterns = router.urls
