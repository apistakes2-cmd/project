"""
URL configuration for first_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",include("hotel.urls")),
    
]
app_name = 'hotel'
urlpatterns = [ 
    path('', views.home, name='home'),
    
    path ('register/', views.register, name='register'), # ο Χρηστης
    path ('login/', views.login, name='login'),
    path ('logout/', views.logout, name='logout'),
    
    path('rooom-types/', views.room_types, name='room_types'),   #ειδη δωματιων
    path('room-types/<int:room_type_id>/', views.room_type_detail, name='room_type_detail'),
    path('room-types/<int:room_type_id>/book/', views.book_type, name='book_type_detail'),
    
    path('rooms/', views.rooms, name='rooms_list'),   #δωματια
    path('rooms/<int:room_id>/', views.room_detail, name='room_detail'),
    
    path('booking-items/', views.bookings, name='booking_items_list'), #κρατησεις
    path('booking-items/clear/', views.booking_detail, name='booking_detail'),
    path('booking-items/<int:booking_id>/', views.booking_detail, name='booking_detail'),
    path('booking-items/<int:booking_id>/update/', views.cancel_booking, name='update_booking'),
    path('booking-items/<int:booking_id>/remove/', views.cancel_booking, name='remove_booking'),
    
    path('bookings/', views.bookings, name='bookings_list'),
    path('bookings/<int:booking_id>/', views.booking_detail, name='booking_detail'),
    path('bookings/<int:booking_id>/update/', views.cancel_booking, name='update_booking'),
    path('bookings/<int:booking_id>/remove/', views.cancel_booking, name='remove_booking'),
    
    path('bookings/<int:booking_id>/payment/', views.payment_page, name='payment_page'),
    path('bookings/<int:booking_id>/payment/process/', views.process_payment, name='process_payment'),\
    path('payments/', views.payment_success, name='payment_success'),
    path('payment/<int:payment_id>/', views.payment_details, name='payment_details'), 
]