from django.contrib import admin

from django.contrib import admin
<<<<<<< Updated upstream
from .models import   UserProfile, Room, BookingItem, Payment, Room_Type, Booking

admin.site.register(UserProfile)
admin.site.register(Room)
admin.site.register(Booking)
admin.site.register(BookingItem)
admin.site.register(Payment)
admin.site.register(Room_Type)
=======
from .models import UserProfile, Room, Cart, CartItem, Booking, BookingItem, Payment

admin.site.register(UserProfile)
admin.site.register(Room)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Booking)
admin.site.register(BookingItem)
admin.site.register(Payment)
>>>>>>> Stashed changes
