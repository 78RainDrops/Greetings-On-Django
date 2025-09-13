from django.shortcuts import render
from django.http import JsonResponse

from datetime import datetime
# Create your views here.

def greet_user(response,name):
    return JsonResponse({'message': f'Hello, {name}'})

def greet_with_language(response):
    name = response.GET.get('name', 'Guess')
    lang = response.GET.get('lang', 'en')
    
    greetings = {
        'en': f'Hello, {name}',
        "es": f"¡Hola, {name}!",
        "fr": f"Bonjour, {name}!",
        "tl": f"Kumusta, {name}!" 
    }
    
    return JsonResponse({'message': greetings.get(lang,greetings['en'])})

def greet(response, name=None):
    lang = response.GET.get('lang', 'en')
    
    greetings = {
        'en': 'Hello',
        "es": "¡Hola",
        "fr": "Bonjour",
        "tl": "Kumusta" 
    }
    
    msg = f"{greetings.get(lang, 'Hello')}, {name or 'Guess'}"
    if not name:
        return JsonResponse({"error": "Name required"}, status=400)
    return JsonResponse({'message': msg})

def get_datetime(response):
    now = datetime.now()
    data = {
        'date': now.strftime("%Y-%m-%d"),
        'time': now.strftime("%H:%M:%S")
    }
    return JsonResponse(data)