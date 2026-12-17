from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from api.v1.serializers import CategorySerializer
from rest_framework.status import HTTP_200_OK, HTTP_404_NOT_FOUND, HTTP_201_CREATED
from rest_framework.exceptions import NotFound
from SA.models import Category

class CategoryView(GenericAPIView):
    permission_classes=[AllowAny]
    serializer_class = CategorySerializer
    
    def get_object(self, pk):
        try:
            return Category.objects.get(id=pk)
        except:
            raise NotFound('Category ID not found')
            
    def get(self, request, pk=None):
        if not pk:
            result = [ctg.response for ctg in Category.objects.all()]
            return Response({'result':'Hozircha yahshi'}, status=HTTP_200_OK)
        else:
            result = self.get_object(pk=pk).response(with_news=True)
        return Response(result, status=HTTP_200_OK)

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
        try:
            ctg = self.get_object(pk=pk)
            name = ctg.name
            ctg.delete()
            return Response({'result':f'Category "{name}" deleted successifully'}, status=HTTP_404_NOT_FOUND)
        except NotFound:
            return Response({'error':'Category ID not found'}, status=HTTP_404_NOT_FOUND)
        except:
            print('boshqa xato')
        return Response({'result':'Category {name} deleted successifully'}, status=HTTP_404_NOT_FOUND)




