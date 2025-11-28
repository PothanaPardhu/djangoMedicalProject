from rest_framework import generics, permissions
from django.utils.timezone import now
from .models import Prescription
from .serializers import PrescriptionSerializer
from users.permissions import IsDoctor, IsPatient

class DoctorPrescriptionCreateView(generics.ListCreateAPIView):
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.IsAuthenticated, IsDoctor]

    def get_queryset(self):
        return Prescription.objects.filter(doctor=self.request.user).order_by("-created_at")

class PatientPrescriptionListView(generics.ListAPIView):
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.IsAuthenticated, IsPatient]

    def get_queryset(self):
        return Prescription.objects.filter(patient=self.request.user).order_by("-created_at")

class PrescriptionDetailView(generics.RetrieveAPIView):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

class ActivePrescriptionListView(generics.ListAPIView):
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.IsAuthenticated, IsPatient]

    def get_queryset(self):
        return Prescription.objects.filter(patient=self.request.user, expires_at__gt=now())
