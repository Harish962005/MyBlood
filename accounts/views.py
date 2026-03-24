from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, BioForm
from .models import Profile

def register_view(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            Profile.objects.create(user=user)  # create empty profile
            login(request, user)
            return redirect('bio')             # new user → bio form
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
          login(request, user)
          profile, created = Profile.objects.get_or_create(user=user)
          if profile.is_profile_complete:
                return redirect('dashboard')
          else:
            return redirect('bio')
    return render(request, 'accounts/login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def bio_view(request):
    profile = request.user.profile
    form = BioForm(instance=profile)
    if request.method == 'POST':
        form = BioForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            p = form.save(commit=False)
            p.is_profile_complete = True
            p.save()
            return redirect('dashboard')
    return render(request, 'accounts/bio_form.html', {'form': form})
@login_required
def profile_view(request):
    profile = request.user.profile
    posts = request.user.post_set.all()   # all posts by this user
    return render(request, 'accounts/profile.html', {'profile': profile, 'posts': posts})

@login_required
def edit_profile(request):
    profile = request.user.profile
    form = BioForm(instance=profile)
    if request.method == 'POST':
        form = BioForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    return render(request, 'accounts/edit_profile.html', {'form': form, 'profile': profile})