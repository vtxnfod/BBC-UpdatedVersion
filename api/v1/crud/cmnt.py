from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.generics import CreateAPIView, GenericAPIView, ListAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from SA.models import Comment
from api.v1.serializers import CommentSerializer

class CommentView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = CommentSerializer

    def get_object(self, pk):
        try:
            return Comment.objects.get(id=pk)
        except Comment.DoesNotExist:
            raise NotFound("Commentary ID not found")

    def perform_serializer(self, data, obj=None, partial=False):
        serializer = self.serializer_class(data=data, instance=obj, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return serializer

    def get(self, request, pk=None):
        if not pk:
            queryset = Comment.objects.all()
            serializer = self.serializer_class(queryset, many=True)
            return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

        comment = self.get_object(pk)
        serializer = self.serializer_class(comment)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = self.perform_serializer(request.data, partial=False)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_201_CREATED)

    def put(self, request, pk):
        comment = self.get_object(pk)
        serializer = self.perform_serializer(request.data, obj=comment, partial=False)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        comment = self.get_object(pk)
        serializer = self.perform_serializer(request.data, obj=comment, partial=True)
        return Response({"result": "Chetko", "data": serializer.data}, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        comment = self.get_object(pk)
        comment.delete()
        return Response({"result": "Chetko", "message": "Commentary deleted"}, status=status.HTTP_200_OK)


class CommentView(ListAPIView, CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = CommentSerializer
    queryset = Comment.objects.all()


class CommentView(ModelViewSet):
    permission_classes = [AllowAny]
    serializer_class = CommentSerializer
    queryset = Comment.objects.all()
    
    def get(self, request, pk=None):
            if pk:
                return self.retrieve()
            else:
                return self.list(request)
          
    
