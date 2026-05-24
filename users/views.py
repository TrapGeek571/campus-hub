from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserProfileForm, UserPictureForm
from .models import UserProfile

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create UserProfile for the new user
            UserProfile.objects.get_or_create(user=user)
            # Log the user in immediately after registration
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            messages.success(request, f"Welcome to Campus Hub, {user.username}! 🎉")
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}! 👋")
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})


@login_required
def profile(request):
    return render(request, 'users/profile.html')


@login_required
def edit_profile(request):
    # Get or create UserProfile
    user_profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Handle profile picture deletion
        if 'delete_picture' in request.POST and user_profile.profile_picture:
            user_profile.profile_picture.delete()
            user_profile.save()
            messages.success(request, 'Profile picture deleted! 🗑️')
            return redirect('edit_profile')
        
        form = UserProfileForm(request.POST, instance=request.user)
        picture_form = UserPictureForm(request.POST, request.FILES, instance=user_profile)
        
        if form.is_valid() and picture_form.is_valid():
            form.save()
            picture_form.save()
            messages.success(request, 'Your profile has been updated successfully! ✅')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)
        picture_form = UserPictureForm(instance=user_profile)
    
    return render(request, 'users/edit_profile.html', {'form': form, 'picture_form': picture_form})