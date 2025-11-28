from django.db import models
from django.conf import settings
from inventory.models import Medicine

class Prescription(models.Model):
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="doctor_prescriptions"
    )
    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="patient_prescriptions"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    notes = models.TextField(blank=True)
    qr_code_image = models.ImageField(upload_to="qr/", blank=True, null=True)

    def __str__(self):
        return f"Rx #{self.id} - {self.patient.username}"

class PrescriptionItem(models.Model):
    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE, related_name="items")
    medicine = models.ForeignKey(Medicine, on_delete=models.PROTECT)
    dosage = models.CharField(max_length=100)      # e.g. "1 tablet"
    frequency = models.CharField(max_length=100)   # e.g. "twice a day"
    duration_days = models.PositiveIntegerField()
    refills_allowed = models.PositiveIntegerField(default=0)
    refills_used = models.PositiveIntegerField(default=0)

    def has_refills_left(self):
        return self.refills_used < self.refills_allowed
