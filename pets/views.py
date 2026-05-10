from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Mascota, Dueno
from .serializers import MascotaSerializer, DuenoSerializer


class MascotaViewSet(viewsets.ModelViewSet):

    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer

    # Búsqueda
    filter_backends = [SearchFilter]
    search_fields = ['nombre', 'especie']


class DuenoViewSet(viewsets.ModelViewSet):

    queryset = Dueno.objects.all()
    serializer_class = DuenoSerializer