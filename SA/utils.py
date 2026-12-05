import requests
import re 
from django.conf import settings
from core.settings import TG_TOKEN 

def contact_message(data):
    message = f'Yangi Contact\nUser:{data['user']}\nPhone: {data['phone']}\nXabar:{data['message']}'
    token = settings.TG_TOKEN
    user_id = settings.TG_USER_ID
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={user_id}&text={message}&parse_mode=HTML"
    requests.get(url)






