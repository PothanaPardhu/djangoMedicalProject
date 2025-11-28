from django.urls import path
from .views import (
    MedicineListCreateView,
    PharmacyStockListCreateView,
    PharmacyStockDetailView,
    MedicineAvailabilityView,
)

urlpatterns = [
    path("medicines/", MedicineListCreateView.as_view(), name="medicines"),
    path("stock/", PharmacyStockListCreateView.as_view(), name="pharmacy-stock"),
    path("stock/<int:pk>/", PharmacyStockDetailView.as_view(), name="pharmacy-stock-detail"),
    path("availability/", MedicineAvailabilityView.as_view(), name="medicine-availability"),
]
 





