from select import select
from django.forms import forms
from django.shortcuts import render
from hotel import models
from hotel.models import Room_Type, Room, BookingItem, Booking, Payment,User
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import redirect 
from django.contrib.auth.decorators import login_required


@csrf_exempt
def home(request):
    return render(request, 'home.html') 

@login_required
def room_types(request):
    room_types =models.Room_Type.objects.all()
    price = models.Room_Type.objects.values_list('price', flat=True)
    description = models.Room_Type.objects.values_list('description', flat=True)    
    image_name = models.Room_Type.objects.values_list('image_name', flat=True)
    
    context = {
        'room_types': room_types,
        'price': price,
        'description': description,
        'image_name': image_name,
    }
    return render(request, 'room_types.html', context)

@login_required
def room_type_detail(request, room_type_id):
    room_type = models.Room_Type.objects.get(id=room_type_id)
    context = {
        'room_type': room_type,
    }
    return render(request, 'room_type_detail.html', context)
