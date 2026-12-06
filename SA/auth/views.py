from django.shortcuts import render, redirect
from SA.auth.models import Otp, User
from django.contrib.auth import login as dj_login, logout as dj_logout, authenticate
from django.contrib.auth.decorators import login_required
from SA.utils import check_password_is_valid, contact_message
from methodism.helper import generate_key, code_decoder
import random
import uuid


def sign_in(request):    
    ctx = {}
    
    if request.POST:
        data = request.POST
        phone = data.get('phone')
        password = data.get('password')
        
        if not phone or not password:
            ctx['error'] = 'Phone and Password required'
            return render(request, 'auth/login.html', ctx)
        
        user = User.objects.filter(phone=phone).first()
        if not user:
            ctx['error'] = 'Bunday User mavjud emas'
            return render(request, 'auth/login.html', ctx)
        
        if not user.is_active:
            ctx['error'] = 'Foydalanuvchi Active emas yoki Ban qilingan'
            return render(request, 'auth/login.html', ctx)
        
        if not user.check_password(str(password)):
            ctx['error'] = "Parol Notog'ri"
            return render(request, 'auth/login.html', ctx)
        
        extra = {
            "data": code_decoder(str({'user_id': user.id}))
        }
        
        code = random.randint(100000, 999999)
        contact_message(f"Sizning otp codingiz: {code}")
        
        token = f"{uuid.uuid4()}${code}${generate_key(20)}"
        shifr = code_decoder(token, l=2)
                
        otp = Otp.objects.create(
            key=shifr,
            mobile=phone,
            extra=extra,
            by='login'
        )
        
        request.session['otp_token'] = otp.key
        return redirect('otp')
            
    return render(request, 'auth/login.html', ctx)


@login_required(login_url='login')
def sign_out(request):
    dj_logout(request)
    return redirect('login')


def register(request):
    ctx = {}
    if request.POST:
        data = request.POST
        name = data.get('name', None)
        phone = data.get('phone', None)
        age = data.get('age', None)
        password = data.get('password', None)
        password_conf = data.get('password_conf', None)
        
        if None in [name, phone, age, password, password_conf]:
            ctx['error'] = "Ma'lumotlar to'lliq emas"
            return render(request, 'auth/register.html', ctx)
        
        if int(age) < 18:
            ctx['error'] = 'Qatga?'
            return render(request, 'auth/register.html', ctx)
        
        if password_conf != password:
            ctx['error'] = 'Parollar mos emas'
            return render(request, 'auth/register.html', ctx)
        
        valid, error_list = check_password_is_valid(password)
        if not valid:
            ctx['error'] = 'Parol talablarga mos emas'
            ctx['error_list'] = error_list
            return render(request, 'auth/register.html', ctx)
        
        user = User.objects.filter(phone=phone).first()
        if user:    
            ctx['error'] = 'Bunday user mavjud'
            return render(request, 'auth/register.html', ctx)
        
        user_data = {
            'phone': phone,
            'age': age,
            'name': name,
            'password': password
        }
                
        code = random.randint(100000, 999999)
        contact_message(f"Sizning otp codingiz: {code}")
        
        token = f"{uuid.uuid4()}${code}${generate_key(20)}"
        shifr = code_decoder(token, l=2)
        
        extra = {
            'data': code_decoder(str(user_data))
        }
                        
        otp = Otp.objects.create(
            key=shifr,
            mobile=phone,
            extra=extra,
            by='regis'
        )
                
        request.session['otp_token'] = otp.key
        return redirect('otp')
    
    return render(request, 'auth/register.html', ctx)
    
    
def otp(request):
    ctx = {}
    
    otp_token = request.session.get('otp_token')
    if not otp_token:
        return redirect('login')
    
    if request.POST:
        data = request.POST
        code = "".join([data.get(f'otp{i}', '') for i in range(1, 7)])
        
        if len(code) != 6:
            ctx['error'] = "Code uzunligi xato"
            return render(request, 'auth/otp.html', ctx)
        
        if not code.isdigit():
            ctx['error'] = "Code tarkibida faqat sonlar bo'lsin"
            return render(request, 'auth/otp.html', ctx)

        baza_otp = Otp.objects.filter(key=otp_token).first()
        if not baza_otp:
            ctx['error'] = "Xato Token"
            return render(request, 'auth/otp.html', ctx)
        
        if baza_otp.is_expired or baza_otp.is_confirmed:
            ctx['error'] = "Token Eskirgan yoki Yaroqsiz"
            return render(request, 'auth/otp.html', ctx)

        if not baza_otp.check_time():
            ctx['error'] = "Token uchun ajratilgan vaqt tugadi"
            return render(request, 'auth/otp.html', ctx)
    
        baza_code = code_decoder(otp_token, l=2, decode=True).split('$')[1]
        if str(baza_code) != str(code):
            baza_otp.add_tries()
            ctx['error'] = 'Xato Code'
            return render(request, 'auth/otp.html', ctx)
        
        extra = eval(code_decoder(baza_otp.extra['data'], decode=True))
        if baza_otp.by == 'login':
            user = User.objects.get(id=extra['user_id'])
        elif baza_otp.by == 'regis':
            user = User.objects.create_user(**extra)
        else:
            ctx['error'] = "No'malum xatolik. Iltimos qayta urinib ko'ring"
            return render(request, 'auth/otp.html', ctx)
            
        dj_login(request, user)
        baza_otp.make_expire(conf=True)
        return redirect('home')
    
    return render(request, 'auth/otp.html', ctx)
