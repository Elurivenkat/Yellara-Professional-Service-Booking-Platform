from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
import random
from .models import Profile, OTP

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        phone = request.POST['phone']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username taken")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.is_active = False
        user.save()

        Profile.objects.create(user=user, phone=phone)

        otp_code = str(random.randint(100000, 999999))
        OTP.objects.create(user=user, code=otp_code)

        send_mail(
            'Yellara - Verify Your Account',
            f'Your OTP is {otp_code}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
        )

        request.session['user_id'] = user.id
        messages.success(request, "OTP sent to email!")
        return redirect('verify_otp')

    return render(request, 'accounts/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, "Login successful!")
                return redirect('dashboard')
            else:
                messages.error(request, "Please verify your email first")
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'accounts/login.html')

def verify_otp(request):
    if request.method == 'POST':
        otp = request.POST['otp']
        user_id = request.session.get('user_id')
        if user_id:
            try:
                user = User.objects.get(id=user_id)
                otp_obj = OTP.objects.get(user=user, code=otp)
                user.is_active = True
                user.save()
                login(request, user)
                otp_obj.delete()
                messages.success(request, "Account verified!")
                return redirect('dashboard')
            except:
                messages.error(request, "Invalid OTP")
    return render(request, 'accounts/verify_otp.html')

@login_required
def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')

def logout_view(request):
    logout(request)
    messages.success(request, "Logged out")
    return redirect('login')