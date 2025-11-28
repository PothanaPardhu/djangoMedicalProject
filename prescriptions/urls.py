from django.urls import path
from .views import (
    DoctorPrescriptionCreateView,
    PatientPrescriptionListView,
    PrescriptionDetailView,
    ActivePrescriptionListView,
)

urlpatterns = [
    path("doctor/", DoctorPrescriptionCreateView.as_view(), name="doctor-prescriptions"),
    path("patient/", PatientPrescriptionListView.as_view(), name="patient-prescriptions"),
    path("patient/active/", ActivePrescriptionListView.as_view(), name="patient-active-prescriptions"),
    path("<int:pk>/", PrescriptionDetailView.as_view(), name="prescription-detail"),
]
