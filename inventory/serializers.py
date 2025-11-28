from rest_framework import serializers
from .models import Medicine, PharmacyStock

class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = "__all__"

class PharmacyStockSerializer(serializers.ModelSerializer):
    medicine = MedicineSerializer(read_only=True)
    medicine_id = serializers.PrimaryKeyRelatedField(
        queryset=Medicine.objects.all(), write_only=True, source="medicine"
    )

    class Meta:
        model = PharmacyStock
        fields = ["id", "pharmacy", "medicine", "medicine_id", "quantity", "price", "updated_at"]
        read_only_fields = ["pharmacy", "updated_at"]

    def create(self, validated_data):
        pharmacy = self.context["request"].user
        return PharmacyStock.objects.create(pharmacy=pharmacy, **validated_data)

    def update(self, instance, validated_data):
        instance.quantity = validated_data.get("quantity", instance.quantity)
        instance.price = validated_data.get("price", instance.price)
        instance.save()
        return instance
