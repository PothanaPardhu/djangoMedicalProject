from django.db.models import Q
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Medicine, PharmacyStock
from .serializers import MedicineSerializer, PharmacyStockSerializer
from .external_apis import search_medicine_rxnorm
from users.permissions import IsPharmacy

class MedicineListCreateView(generics.ListCreateAPIView):
    queryset = Medicine.objects.all()
    serializer_class = MedicineSerializer
    permission_classes = [permissions.IsAuthenticated]

class PharmacyStockListCreateView(generics.ListCreateAPIView):
    serializer_class = PharmacyStockSerializer
    permission_classes = [permissions.IsAuthenticated, IsPharmacy]

    def get_queryset(self):
        return PharmacyStock.objects.filter(pharmacy=self.request.user)

class PharmacyStockDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = PharmacyStockSerializer
    permission_classes = [permissions.IsAuthenticated, IsPharmacy]

    def get_queryset(self):
        return PharmacyStock.objects.filter(pharmacy=self.request.user)

class MedicineAvailabilityView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        name = request.query_params.get("q")
        if not name:
            return Response({"detail": "q (medicine name) is required"}, status=400)

        qs = PharmacyStock.objects.select_related("medicine", "pharmacy").filter(
            Q(medicine__name__icontains=name) | Q(medicine__generic_name__icontains=name),
            quantity__gt=0,
        )

        results = []
        for stock in qs:
            results.append(
                {
                    "pharmacy": stock.pharmacy.username,
                    "address": stock.pharmacy.address,
                    "lat": stock.pharmacy.lat,
                    "lng": stock.pharmacy.lng,
                    "medicine": stock.medicine.name,
                    "generic_name": stock.medicine.generic_name,
                    "price": str(stock.price),
                    "quantity": stock.quantity,
                }
            )

        # optional external enrichment
        external = search_medicine_rxnorm(name)
        return Response({"local_availability": results, "external_info": external})
