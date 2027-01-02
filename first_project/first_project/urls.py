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
    path("logout/", views.logout_view, name="logout"),
    path("room_types/", views.room_types, name='room_types'), #ειδη δωματιων
    path('room-types/<int:room_id>/', views.book_room, name='book_room'), 
    path("cart/", views.cart_view, name='cart'), #καλαθι
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name='remove_from_cart'), #διαγραφη απο το καλαθι
]