from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth import login
from .models import Profile
from django.contrib.auth.decorators import login_required
from .forms import UserUpdateForm, ProfileUpdateForm


# REGISTER FUNCTION
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Create profile
            Profile.objects.create(
                user=user,
                profile_pic=request.FILES.get('profile_pic'),
                contact_number=request.POST.get('contact_number')
            )

            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


# PROFILE FUNCTION
@login_required
def profile(request):

    # AUTO CREATE PROFILE IF NOT EXISTS
    profile_obj, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile_obj
        )

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('profile')

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile_obj)

    return render(request, 'profile.html', {
        'u_form': u_form,
        'p_form': p_form
    })