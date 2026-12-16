from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from api.v1.serializers import CategorySerializer
from rest_framework.status import HTTP_200_OK, HTTP_404_NOT_FOUND, HTTP_201_CREATED


class CategoryView(GenericAPIView):
    permission_classes=[AllowAny]
    serializer_class = CategorySerializer

    def get(self, request, pk=None):
        
        return Response({'result':'Hozircha yahshi'}, status=HTTP_200_OK)

    def post(self, request):
        ...
        return Response({'result':'Hozircha yahshi'}, status=HTTP_201_CREATED)
    
    def put(self, request, pk):
        ...
        return Response({'result':'Hozircha yahshi'}, status=HTTP_200_OK)
    
    def patch(self, request, pk):
        ...
        return Response({'result':'Hozircha yahshi'}, status=HTTP_200_OK)
    
    def delete(self, request, pk):
        ...
        return Response({'result':'Hozircha yahshi'}, status=HTTP_404_NOT_FOUND)




