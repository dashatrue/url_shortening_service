from . import views
from django.urls import path, include
from django.urls import path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="URL Shortener API",
      default_version='v1',
      description="API documentation",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('shorten/', views.short_url),
    path('shorten/<str:short_code>/', views.short_url),
    path('shorten/<str:short_code>/stats/', views.get_stats),
    path("r/<str:short_code>/", views.redirect_url),
]