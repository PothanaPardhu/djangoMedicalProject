import qrcode
from io import BytesIO
from django.core.files.base import ContentFile

def generate_prescription_qr(prescription):
    data = {
        "prescription_id": prescription.id,
        "patient": prescription.patient.username,
        "doctor": prescription.doctor.username,
    }
    qr = qrcode.QRCode(box_size=10, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    file_name = f"prescription_{prescription.id}.png"
    return ContentFile(buffer.getvalue(), name=file_name)
