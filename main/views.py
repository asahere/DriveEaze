from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def user_personal_reg(request):
    print("Registration view called")  # Debug print
    if request.method == 'POST':
        # Process the form data
        # You can add your database logic here
        return render(request, "user/user_car_reg.html")
    return render(request, "user/user_personal_reg.html")
from django.shortcuts import render, redirect

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Please enter both username and password')
            return render(request, "user/user_login.html")
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('user_home_page')
        else:
            messages.error(request, 'Invalid username or password')
            return render(request, "user/user_login.html")
            
    return render(request, "user/user_login.html")
def user_home_page(request):
    return render(request, "user/user_home_page.html")
def user_car_reg(request):
    if request.method == 'POST':
        # Here you would normally save the car details
        # For now, we'll just redirect to login
        return redirect('home')  # redirects to the root URL (login page)
    return render(request, "user/user_car_reg.html")
def driver_personal_reg(request):
    return render(request, "driver/driver_personal_reg.html")
def driver_doc_reg(request):
    return render(request, "driver/driver_doc_reg.html")
def driver_login(request):
    return render(request, "driver/driver_login.html")
def driver_home(request):
    return render(request, "driver/driver_home.html")







