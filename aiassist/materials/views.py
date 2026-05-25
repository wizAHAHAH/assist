from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Material
from .serializers import MaterialSerialazer

# Create your views here.
@api_view(['GET'])
def materials_list(request):
    materials = Material.objects.all()

    serializer = MaterialSerialazer(materials, many=True)

    return Response(serializer.data)

