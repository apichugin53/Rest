from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from rest_framework import routers
from rest_framework.reverse import reverse_lazy
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from quiz.views import SectionViewSet, ArticleViewSet, QuestionViewSet
from users.views import UserViewSet

router = routers.DefaultRouter()
router.register('users', UserViewSet)
router.register('sections', SectionViewSet)
router.register('articles', ArticleViewSet)
router.register('questions', QuestionViewSet)

urlpatterns = [
    path('', RedirectView.as_view(url=reverse_lazy('api-root'))),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls), name='api-root'),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api-auth/', include("rest_framework.urls", namespace="rest_framework")),
]
