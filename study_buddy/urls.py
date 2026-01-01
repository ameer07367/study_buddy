from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.dashboard.urls')),  # <-- include the dashboard app URLs
]
