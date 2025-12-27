from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm,UserChangeForm
from django.contrib.auth import login,logout
from account.forms import RegistrationForm,editForm
from django.contrib.auth.models import User

def signup(request):
    if request.method=="POST":
        form=RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Automatically log in the user after registration
            login(request, user)
            return redirect('account:profile')
    else:
        form=RegistrationForm()
    return render(request,'account/signup.html',{'form' : form})

def loginView(request):
    if request.method == 'POST':
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            # Redirect to next parameter or default to profile
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('account:profile')
    else:
        form=AuthenticationForm()
    return render(request,'account/login.html',{'form': form})

def logoutView(request):
    logout(request)
    return redirect('account:login')

from django.contrib.auth.decorators import login_required

@login_required
def profileView(request):
    user=request.user
    print(user)
    print("Get")
    form=editForm(instance=user)
    args = { 'user' : request.user,'form' : form}
    print(form)
    return render(request,'account/profile.html',args)

@login_required
def editView(request):
    if request.method == "POST":
        print("POST")
        form=editForm(request.POST,instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('account:profile')