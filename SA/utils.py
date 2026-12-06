import requests
from django.conf import settings

def check_password_is_valid(password: str):
    error_list = []
    if password.isalpha():
        error_list.append('Parollar hammasi faqat harf bo\'lmasin')
    
    if password.isdigit():
        error_list.append('Parollar hammasi faqat son bo\'lmasin')
        
    if password.islower():
        error_list.append('Parollar hammasi faqat kichik harf bo\'lmasin')
        
    if password.isupper():
        error_list.append('Parollar hammasi katta harf bo\'lmasin')
            
    if password.isalnum():
        error_list.append('Parolda symbol qatnashsin')
    
    if 8 > len(password) > 15:
        error_list.append('Parol uzunligi juda qisqa yoki uzun')
    
    if error_list:
        return False, error_list
    
    return True, error_list

def contact_message(data):
    message = f'Yangi Contact\nUser:{data['user']}\nPhone: {data['phone']}\nXabar:{data['message']}'
    token = settings.TG_TOKEN
    user_id = settings.TG_USER_ID
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={user_id}&text={message}&parse_mode=HTML"
    requests.get(url)


def markaziy_bank(list):
    url = 'https://cbu.uz/ru/arkhiv-kursov-valyut/json/'
    response = requests.get(url).json()
    result = [x for x in response if x['Ccy'].lower in list]
    
    print("\nMarkaziy bankga borib keldi\n")
    return result
        




