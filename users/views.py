from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login

# Create your views here.

def RegisterView(request):
    if request.user.is_authenticated:
        return HttpResponseRedirect(reverse('listar_produtos'))

    if request.method == 'POST':
        form = UserCreationForm(data=request.POST)
        if form.is_valid():
            novo_user = form.save()
            autenticated_user = authenticate(username=novo_user.username, password= request.POST['password1'])
            login(request, autenticated_user)
            return HttpResponseRedirect(reverse('listar_produtos'))
    else:
        form = UserCreationForm()
    
    context = {
        'form':form
    }
    return render(request, 'users/cadastro.html', context)