from rest_framework import serializers
from .models import Prescription, PrescriptionItem
from .qr_utils import generate_prescription_qr
from inventory.models import Medicine

class PrescriptionItemSerializer(serializers.ModelSerializer):
    medicine_id = serializers.PrimaryKeyRelatedField(
        queryset=Medicine.objects.all(), source="medicine", write_only=True
    )
    medicine_name = serializers.CharField(source="medicine.name", read_only=True)

    class Meta:
        model = PrescriptionItem
        fields = [
            "id",
            "medicine_id",
            "medicine_name",
            "dosage",
            "frequency",
            "duration_days",
            "refills_allowed",
            "refills_used",
        ]

class PrescriptionSerializer(serializers.ModelSerializer):
    items = PrescriptionItemSerializer(many=True)
    qr_code_url = serializers.ImageField(source="qr_code_image", read_only=True)

    class Meta:
        model = Prescription
        fields = [
            "id",
            "doctor",
            "patient",
            "created_at",
            "expires_at",
            "notes",
            "items",
            "qr_code_url",
        ]
        read_only_fields = ["doctor", "created_at", "qr_code_url"]

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        doctor = self.context["request"].user
        prescription = Prescription.objects.create(doctor=doctor, **validated_data)
        for item_data in items_data:
            PrescriptionItem.objects.create(prescription=prescription, **item_data)
        # generate QR after creation
        qr_file = generate_prescription_qr(prescription)
        prescription.qr_code_image.save(qr_file.name, qr_file, save=True)
        return prescription
