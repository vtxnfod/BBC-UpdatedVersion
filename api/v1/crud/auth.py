from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_400_BAD_REQUEST
from methodism.error_messages import MESSAGE
from SA.auth.models import User
from rest_framework.authtoken.models import Token
from base.helper import BearerAuth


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

        if not user.check_password_is_valid(data["password"]):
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
            