
from django.shortcuts import render
from django.http import JsonResponse
from .bot import get_response

def home(request):
    return render(request, 'chatbot/index.html')


def chatbot_response(request):
    user_message = request.GET.get('message')
    response = get_response(user_message)
    return JsonResponse({'response': response})


# Create your views here.
