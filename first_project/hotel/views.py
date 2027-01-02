from datetime import date
from select import select
from django.contrib import messages
from django.forms import forms
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from hotel import models
from hotel.models import Room_Type, Room, BookingItem, Booking, Payment,User
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import redirect 
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout



@csrf_exempt
def home(request):
    return render(request, 'home.html') 

def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("home")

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

def room_types(request):
    in_cart = BookingItem.objects.filter(booking__status="pending").values_list("room_id", flat=True)
    all_types = Room_Type.objects.all()

    for rt in all_types:
        rt.available_rooms = (
            Room.objects.filter(room_type=rt, is_available=True)
            .exclude(id__in=in_cart)
            .count()
        )

    cart_count = 0
    if request.user.is_authenticated:
        cart_count = BookingItem.objects.filter(user=request.user, booking__status="pending").count()

    return render(request, "room_types.html", {
        "room_types": all_types,
        "cart_count": cart_count,
    })


@login_required
def book_room(request, room_id):
    room_type = get_object_or_404(Room_Type, id=room_id)
    in_cart = BookingItem.objects.filter(booking__status="pending").values_list("room_id", flat=True)
    available_rooms = Room.objects.filter(room_type=room_type, is_available=True).exclude(id__in=in_cart)
    cart_count = BookingItem.objects.filter(user=request.user, booking__status="pending").count()
    error = None

    if request.method == "POST":
        check_in_str = request.POST.get("check_in")
        check_out_str = request.POST.get("check_out")
        next_step = request.POST.get("next", "cart")

        if not check_in_str or not check_out_str:
            error = "Please select both dates."
        else:
            check_in = date.fromisoformat(check_in_str)
            check_out = date.fromisoformat(check_out_str)

            if check_in < date.today():
                error = "Check-in date cannot be in the past."
            elif check_out <= check_in:
                error = "Check-out must be after check-in."
            else:
                room = available_rooms.first()
                if not room:
                    error = "No rooms available for this type."
                else:
                    nights = (check_out - check_in).days
                    total_price = nights * room_type.price

                    cart, _ = Booking.objects.get_or_create(user=request.user, status="pending")
                    BookingItem.objects.create(
                        user=request.user,
                        booking=cart,
                        room=room,
                        check_in_date=check_in,
                        check_out_date=check_out,
                        total_price=total_price,
                    )
                    cart.total_price = sum(item.total_price for item in cart.items.all())
                    cart.save()

                    messages.info(request, f"Added {room_type.name} ({nights} nights, {total_price}€) to your cart.")
                    if next_step == "rooms":
                        return redirect("room_types")
                    return redirect("cart")

    return render(request, "booking.html", {
        "room_type": room_type,
        "available_count": available_rooms.count(),
        "cart_count": cart_count,
        "today": date.today().isoformat(),
        "error": error,
    })


@login_required
def cart_view(request):
    cart = Booking.objects.filter(user=request.user, status="pending").first()
    items = cart.items.all() if cart else []
    cart_total = sum(item.total_price for item in items)
    error = None

    if request.method == "POST":
        phone = request.POST.get("phone", "").strip()
        payment_method = request.POST.get("payment_method", "").strip()

        if not items:
            error = "Your cart is empty."
        elif not phone or not payment_method:
            error = "Please enter your phone number and payment method."
        else:
            for item in items:
                item.room.is_available = False
                item.room.save()

            cart.contact_phone = phone
            cart.total_price = cart_total
            cart.status = "confirmed"
            cart.save()

            Payment.objects.create(
                booking=cart,
                amount=cart_total,
                payment_method=payment_method,
            )

            messages.success(request, f"Booked {len(items)} room(s) — total {cart_total:.2f}€.")
            return redirect("room_types")

    return render(request, "cart.html", {
        "items": items,
        "cart_total": cart_total,
        "error": error,
    })


@login_required(login_url="login")
def remove_from_cart(request, item_id):
    if request.method == "POST":
        item = get_object_or_404(BookingItem, id=item_id, user=request.user, booking__status="pending")
        cart = item.booking
        item.delete()
        cart.total_price = sum(i.total_price for i in cart.items.all())
        cart.save()
    return redirect("cart")