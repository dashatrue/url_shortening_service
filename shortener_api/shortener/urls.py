from . import views
from django.urls import path, include

urlpatterns = [
    path('shorten/', views.short_url),
    path('shorten/<str:short_code>/', views.short_url),
    path('shorten/<str:short_code>/stats/', views.get_stats)
]