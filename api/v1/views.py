from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK
from rest_framework.permissions import AllowAny, IsAuthenticated
from SA.models import New
from rest_framework.exceptions import NotFound

#GET -> Asosan Backendan ma'lumot so'rash uchun
#POST -> Bazaga ma'lumot yuborish uchun
#PUT -> To'lliq Update uchun 
#PATCH -> Partial Update uchun
#DELETE -> O'chirish uchun zapros


#CRUD -> Create, Read, Update, Delete



class TestView(APIView):
    permission_classes = [AllowAny]
    def get(self,request, pk=None, *args, **kwargs):
        if pk:
            natija = New.objects.filter(id=pk).first()
            if not natija:
                raise NotFound('Bunaqa ID ga yangilik yoq')
        else:
            for i in New.objects.all().order_by('-id'):
                natija.append(i.response())
        natija = []
        ctx = {
            'response':'Mening birinchi GET zaprosim'
        }
        return Response(ctx, status=HTTP_200_OK)
    
    def post(self, request, *args, **kwargs):
        ctx={
            'response':'Bu POST zaprosi'
        }
        
    def put(self, request, *args, **kwargs):
        ctx={
            'response':'Bu POST zaprosi'
        }
        
    def patch(self, request, *args, **kwargs):
        ctx={
            'response':'Bu POST zaprosi'
        }
        
    def delete(self, request, *args, **kwargs):
        ctx={
            'response':'Bu POST zaprosi'
        }