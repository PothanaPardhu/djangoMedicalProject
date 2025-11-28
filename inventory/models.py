from django.db import models
from django.conf import settings

class Medicine(models.Model):
    name = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200, blank=True)
    manufacturer = models.CharField(max_length=200, blank=True)
    strength = models.CharField(max_length=100, blank=True)  # e.g. "500 mg"
    rxnorm_code = models.CharField(max_length=50, blank=True)  # optional external API mapping

    def __str__(self):
        return self.name

class PharmacyStock(models.Model):
    pharmacy = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, limit_choices_to={"role": "pharmacy"}
    )
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("pharmacy", "medicine")

    def __str__(self):
        return f"{self.medicine.name} @ {self.pharmacy.username}"
