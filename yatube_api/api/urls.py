from django.urls import include, path
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.routers import DefaultRouter

from .views import GroupViewSet

router = DefaultRouter()
router.register('groups', GroupViewSet)

urlpatterns = [
    path('api-token-auth/', ObtainAuthToken.as_view()),
    path('', include(router.urls)),
]
