from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.status import HTTP_401_UNAUTHORIZED,HTTP_400_BAD_REQUEST
from methodism.error_messages import MESSAGE
from SA.auth.models import User


class LoginView(APIView):
    permission_classes = [AllowAny]
    
    
    def post(self, request):
        data = request.data
        print(data)
        
        if "phone" not in data or "password" not in data:
            return Response({'error':MESSAGE['DataNotFull']}, status=HTTP_401_UNAUTHORIZED)
        
        user = User.objects.all(phone=data["phone"]).first()
        if not user:
            return Response({'error':MESSAGE['UserNotFound']}, status=HTTP_400_BAD_REQUEST)
        
        
        if not user.is_active:
            return Response({'error':MESSAGE['UserPasswordError']}, status=HTTP_400_BAD_REQUEST)
            
        # if user.check_password_is_valid(data['password']):
            # return Response({'error':MESSAGE['UserPasswordError']}, status=HTTP_400_BAD_REQUEST)