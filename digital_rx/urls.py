from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("Digital Prescription API is running.")

urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls, name="admin-site"),
    path("api/users/", include("users.urls")),
    path("api/prescriptions/", include("prescriptions.urls")),
    path("api/inventory/", include("inventory.urls")),
]