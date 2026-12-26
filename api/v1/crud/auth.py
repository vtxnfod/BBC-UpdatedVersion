from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_400_BAD_REQUEST, HTTP_500_INTERNAL_SERVER_ERROR 
from methodism.error_messages import MESSAGE
from SA.auth.models import User
from rest_framework.authtoken.models import Token
from base.helper import BearerAuth
from SA.utils import check_password_is_valid

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        data = request.data

        if "phone" not in data or "password" not in data:
            return Response({"error": MESSAGE["DataNotFull"]}, status=HTTP_400_BAD_REQUEST)

        user = User.objects.filter(phone=data["phone"]).first()
        if not user:
            return Response({"error": MESSAGE["UserNotFound"]}, status=HTTP_400_BAD_REQUEST)

        if not user.is_active:
            return Response({"error": MESSAGE["UserPasswordError"]}, status=HTTP_400_BAD_REQUEST)

        if not user.check_password(data["password"]):
            return Response({"error": MESSAGE["UserPasswordError"]}, status=HTTP_400_BAD_REQUEST)

        token, created = Token.objects.get_or_create(user=user)

        ctx = {
            "access_token": token.key,
        }

        return Response(ctx, status=HTTP_201_CREATED if created else HTTP_200_OK)
    
    
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes=[BearerAuth]

    def post(self, request):
        try:
            Token.objects.get(user=request.user).delete()
        except:
            return Response({'success':MESSAGE['LogedOut']})
        
        
class RegisterView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        
        data = request.data
        phone = data.get('phone')
        name = data.get('name')
        age = data.get('age')
        password = data.get('password')
        
        if int(age) < 19:
            return Response([{
            'error':
                {
                    'en':'Your age is too small.You need to be at least 18 y.o.',
                    'ru':'Ваш возраст слишком мал. Вам должно быть не менее 18 лет.',
                    'uz':'Sizning yoshingiz pas. Siz kamida 18 yosh bo\'lishingiz kerak'
                }
            }], status=400)
        
        if None in [password, phone, name, age]:
            return Response({'error':MESSAGE['DataNotFull']}, status=HTTP_400_BAD_REQUEST)
        
        
        valid, data = check_password_is_valid(str(password))
        if not valid:
            return Response({'error':MESSAGE['PasswordError']}, status=HTTP_400_BAD_REQUEST)
        
        user = User.objects.filter(phone=phone, name=name).first()
        if user:
            return Response([{
                'error':
                    {
                        'en':'User already exists.',
                        'ru':'Пользователь уже существует.',
                        'uz':'Foydalanuchi mavjud.'
                    }
                }], status=HTTP_400_BAD_REQUEST)
        user_data = {
            'name':name,
            'phone':phone,
            'password':password,
            'age':age 
        }
        
        user = User.objects.create(**user_data)  
        if not user:
            return Response([{'error':MESSAGE['UndefinedError']}], status=HTTP_500_INTERNAL_SERVER_ERROR)
              
        token, created = Token.objects.get_or_create(user=user)
        return Response([{'accesss_token':token}], status=HTTP_201_CREATED if created else HTTP_200_OK)
        
            