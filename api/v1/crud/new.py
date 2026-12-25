# api/v1/crud/new.py
from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.generics import CreateAPIView, GenericAPIView, ListAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from SA.models import New
from api.v1.serializers import NewSerializer


# 1. GenericAPIView (с твоим get_object, perform_serializer и {'result': 'Chetko'})
class NewGenericView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = NewSerializer

    def get_object(self, pk):
        try:
            return New.objects.get(id=pk)
        except New.DoesNotExist:
            raise NotFound("New ID not found")

    def perform_serializer(self, data, obj=None, partial=False):
        serializer = self.serializer_class(data=data, instance=obj, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return serializer

    def get(self, request, pk=None):
        if not pk:
            queryset = New.objects.all()
            serializer = self.serializer_class(queryset, many=True)
            return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

        item = self.get_object(pk)
        serializer = self.serializer_class(item)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = self.perform_serializer(request.data, partial=False)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_201_CREATED)

    def put(self, request, pk):
        item = self.get_object(pk)
        serializer = self.perform_serializer(request.data, obj=item, partial=False)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        item = self.get_object(pk)
        serializer = self.perform_serializer(request.data, obj=item, partial=True)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        item = self.get_object(pk)
        item.delete()
        return Response({"result": "Chetko", "message": "New deleted"}, status=status.HTTP_200_OK)


# 2. ListAPIView + CreateAPIView
class NewListCreateView(ListAPIView, CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = NewSerializer
    queryset = New.objects.all()


# 3. ModelViewSet (с твоим методом get)
class NewViewSet(ModelViewSet):
    permission_classes = [AllowAny]
    serializer_class = NewSerializer
    queryset = New.objects.all()

    def get(self, request, pk=None):
        if pk:
            return self.retrieve(request, pk=pk)
        else:
            return self.list(request)
