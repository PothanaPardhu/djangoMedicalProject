from django.utils.timezone import now, timedelta
from django.core.mail import send_mail
from .models import Prescription, PrescriptionItem

def daily_prescription_checks():
    today = now()
    soon = today + timedelta(days=2)

    expiring = Prescription.objects.filter(expires_at__range=(today, soon))
    for rx in expiring:
        if rx.patient.email:
            send_mail(
                "Prescription expiry alert",
                f"Your prescription #{rx.id} will expire soon.",
                "no-reply@example.com",
                [rx.patient.email],
                fail_silently=True,
            )

    items = PrescriptionItem.objects.filter(refills_allowed__gt=models.F("refills_used"))
    for item in items:
        rx = item.prescription
        if rx.patient.email:
            send_mail(
                "Refill reminder",
                f"You have refills remaining for medicine {item.medicine.name} in prescription #{rx.id}.",
                "no-reply@example.com",
                [rx.patient.email],
                fail_silently=True,
            )
