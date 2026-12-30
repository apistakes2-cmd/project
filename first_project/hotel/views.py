from select import select
from django.shortcuts import render
from hotel.models import Room_Type, Room, BookingItem, Booking, Payment,UserProfile
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def home(request):
    return render(request, 'home.html') 

@csrf_exempt
def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        UserProfile.objects.create( 
            username = name,  
            email = email,
            password = password,
            phone_number = phone ) 
        print(f"Received registration data: Name={name}, Email={email}, Password={password}, Phone={phone}")
    return render(request, 'register.html')

