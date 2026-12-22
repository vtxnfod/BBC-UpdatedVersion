from rest_framework.generics import GenericAPIView, ListAPIView,CreateAPIView, DestroyAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from api.v1.serializers import CategorySerializer
from rest_framework.status import HTTP_200_OK, HTTP_404_NOT_FOUND, HTTP_201_CREATED
from rest_framework.exceptions import NotFound
from SA.models import Category
from rest_framework.viewsets import ModelViewSet

class CategoryView(GenericAPIView):
    permission_classes=[AllowAny]
    serializer_class = CategorySerializer
    
    def get_object(self, pk):
        try:
            return Category.objects.get(id=pk)
        except:
            raise NotFound('Category ID not found')
    
    def perform_serializer(self, data, obj=None, partial=None):
        serializer = self.serializer_class(data=data, instance=obj, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return serializer
            
            
            
    def get(self, request, pk=None):
        if not pk:
            result = [ctg.response for ctg in Category.objects.all()]
            return Response({'result':'Hozircha yahshi'}, status=HTTP_200_OK)
        else:
            result = self.get_object(pk=pk).response(with_news=True)
        return Response(result, status=HTTP_200_OK)

    def post(self, request):
        data = request.data
        serializer = self.perform_serializer(data)
        
        ctx={
            'result':'Hozircha yahshi',
            'data':serializer.data
        }
        
        return Response(ctx, status=HTTP_201_CREATED)
    
    def put(self, request, pk):   #FULL EDIT
        data = request.data
        obj= self.get_object(pk)
        serializer = self.perform_serializer(data, obj=obj)
        
        ctx={
            'result':'Hozircha yahshi',
            'data':serializer.data
        }
        
        return Response(ctx, status=HTTP_200_OK)
    
    def patch(self, request, pk):   #PARTIAL EDIT
        data = request.data
        obj = self.get_object(pk)
        
        serializer = self.perform_serializer(data, obj=obj, partial=True)
        ctx={
            'result':'Hozircha yahshi',
            'data':serializer.data
        }
        
        return Response(ctx, status=HTTP_200_OK)
    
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


class CategoryView(ListAPIView, CreateAPIView, DestroyAPIView):
    permission_classes = [AllowAny]
    serializer_class = CategorySerializer
    queryset=Category.objects.all()
    


class CategoryView(ModelViewSet):
    permission_classes = [AllowAny]
    serializer_class = CategorySerializer
    queryset=Category.objects.all()
    
    def get(self, request, pk=None):
        if pk:
            return self.retrieve()
        else:
            return self.list(request)
        
    def get(self, request, pk=None):
        return self.list(request) if not pk else self.retrieve(request)