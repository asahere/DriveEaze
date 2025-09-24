from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import UserPersonalRegForm, UserProfileForm, LoginForm, DriverProfileForm
from .models import UserProfile, DriverProfile

def user_personal_reg(request):
    """Step 1 of User Registration: Personal Details"""
    if request.method == 'POST':
        form = UserPersonalRegForm(request.POST)
        if form.is_valid():
            # Store form data in session and redirect to the next step
            request.session['user_reg_data'] = form.cleaned_data
            return redirect('user_profile_reg')
    else:
        form = UserPersonalRegForm()
    return render(request, "user/user_personal_reg.html", {'form': form})

def user_profile_reg(request):
    """Step 2 of User Registration: Profile Details (replaces user_car_reg)"""
    if 'user_reg_data' not in request.session:
        messages.error(request, "Please complete the personal details first.")
        return redirect('user_personal_reg')

    if request.method == 'POST':
        form = UserProfileForm(request.POST)
        if form.is_valid():
            personal_data = request.session.pop('user_reg_data')
            
            # Create User
            user = User.objects.create_user(
                username=personal_data['username'],
                email=personal_data['email'],
                password=personal_data['password'],
                first_name=personal_data['first_name'],
                last_name=personal_data['last_name']
            )
            
            # Create UserProfile
            UserProfile.objects.create(
                user=user,
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address']
            )
            
            messages.success(request, "Registration successful! Please log in.")
            return redirect('user_login')
    else:
        form = UserProfileForm()
    return render(request, "user/user_profile_reg.html", {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                # Check if the user has a user profile (and not a driver profile)
                if hasattr(user, 'userprofile'):
                    login(request, user)
                    return redirect('user_home_page')
                else:
                    messages.error(request, 'Access denied. This is not a user account.')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, "user/user_login.html", {'form': form})

@login_required
def user_home_page(request):
    # Ensure only users with a UserProfile can access this page
    if not hasattr(request.user, 'userprofile'):
        messages.error(request, "Access Denied: You are not a registered user.")
        return redirect('driver_home') # Or a generic access-denied page
    return render(request, "user/user_home_page.html")

def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

# --- Driver Views ---

def driver_registration(request):
    """Combined registration for Driver User and Profile"""
    if request.method == 'POST':
        user_form = UserPersonalRegForm(request.POST)
        profile_form = DriverProfileForm(request.POST, request.FILES)
        if user_form.is_valid() and profile_form.is_valid():
            personal_data = user_form.cleaned_data
            user = User.objects.create_user(
                username=personal_data['username'], email=personal_data['email'],
                password=personal_data['password'], first_name=personal_data['first_name'],
                last_name=personal_data['last_name']
            )
            # Create DriverProfile and link it to the new user
            driver_profile = profile_form.save(commit=False)
            driver_profile.user = user
            driver_profile.save()
            messages.success(request, "Driver registration successful! Please log in.")
            return redirect('driver_login')
    else:
        user_form = UserPersonalRegForm()
        profile_form = DriverProfileForm()
    return render(request, "driver/driver_register.html", {'user_form': user_form, 'profile_form': profile_form})

def driver_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                # Check if the user has a driver profile
                if hasattr(user, 'driverprofile'):
                    login(request, user)
                    return redirect('driver_home')
                else:
                    messages.error(request, 'Access denied. This is not a driver account.')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, "driver/driver_login.html", {'form': form})

@login_required
def driver_home(request):
    # Ensure only users with a DriverProfile can access this page
    if not hasattr(request.user, 'driverprofile'):
        messages.error(request, "Access Denied: You are not a registered driver.")
        return redirect('user_home_page') # Or a generic access-denied page
    return render(request, "driver/driver_home.html")
