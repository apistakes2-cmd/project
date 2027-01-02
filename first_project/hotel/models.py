from django.db import models
from django.conf import settings
from django.contrib.auth.models import User 

class Room_Type(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_name = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return self.name

class Room(models.Model):
    room_number = models.CharField(max_length=10, unique=True)
    room_type = models.ForeignKey(Room_Type, on_delete=models.CASCADE)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Room {self.room_number} ({self.room_type})"
  
class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Σε εκκρεμότητα"),
        ("confirmed", "Επιβεβαιωμένη"),
        ("completed", "Ολοκληρωμένη"),
        ("cancelled", "Ακυρωμένη"), 
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    contact_phone = models.CharField(max_length=20)
    total_price = models.DecimalField(max_digits=10, decimal_places=2,default=0.00)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking #{self.pk} - {self.user.username} ({self.status})"

   
class BookingItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    booking = models.ForeignKey( Booking, on_delete=models.CASCADE, related_name="items",null=True, blank=True, )
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.room} ({self.check_in_date} - {self.check_out_date})"


class Payment(models.Model):
    payment_choices = [
        ("credit_card", "Credit Card"),
        ("paypal", "PayPal"),
        ("cash", "Cash"),
    ]
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    payment_date = models.DateTimeField(auto_now_add=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50, choices=payment_choices)
    
    def __str__(self):
        return f"Payment #{self.pk} - {self.amount}€"




    



    
    

