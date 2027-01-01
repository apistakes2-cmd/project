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
from django.contrib.auth import forms
from django.contrib.auth.forms import UserCreationForm
from django.urls import  path, reverse_lazy
from django.contrib.auth import views as auth_views
from django.views.generic import CreateView
from hotel import views
from django import forms
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        fields = ['username', 'email']


app_name = 'hotel'
urlpatterns = [  
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', CreateView.as_view(template_name='register.html',form_class=RegisterForm,success_url=reverse_lazy('login')),name='register'),
    path ('login/', auth_views.LoginView.as_view(template_name='login.html',next_page='/room_types/'), name='login'), 
    #path('logout/', auth_views.LogoutView.as_view(next_page='/login/'),
      #   name='logout'),
    path("room_types/", views.room_types, name='room_types'), #ειδη δωματιων
    path('room-types/<int:room_type_id>/', views.room_type_detail, name='room_type_detail'), # change room types
    #path('room-types/<int:room_type_id>/book/', views.book_type, name='book_type_detail'),
      
   # path('booking-items/', auth_views.bookings, name='booking_items_list'), #κρατησεις
   # path('booking-items/clear/', auth_views.booking_detail, name='booking_detail'),
   # path('booking-items/<int:booking_id>/', auth_views.booking_detail, name='booking_detail'),
   # path('booking-items/<int:booking_id>/update/', auth_views.cancel_booking, name='update_booking'),
   # path('booking-items/<int:booking_id>/remove/', auth_views.cancel_booking, name='remove_booking'),
    
   # path('bookings/', auth_views.bookings, name='bookings_list'),
   # path('bookings/<int:booking_id>/', auth_views.booking_detail, name='booking_detail'),
   # path('bookings/<int:booking_id>/update/', auth_views.cancel_booking, name='update_booking'),
   # path('bookings/<int:booking_id>/remove/', auth_views.cancel_booking, name='remove_booking'),
    
   # path('bookings/<int:booking_id>/payment/', auth_views.payment_page, name='payment_page'),
   # path('bookings/<int:booking_id>/payment/process/', auth_views.process_payment, name='process_payment'),\
   # path('payments/', auth_views.payment_success, name='payment_success'),
   # path('payment/<int:payment_id>/', auth_views.payment_details, name='payment_details'), 
]