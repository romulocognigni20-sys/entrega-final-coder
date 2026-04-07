from django.shortcuts import render, redirect
from .forms import RegistroForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Perfil
from .forms import PerfilForm
from django.contrib.auth import logout
def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/accounts/login/')
    else:
        form = RegistroForm()

    return render(request, 'usuarios/registro.html', {'form': form})



@login_required
def perfil(request):
    perfil, created = Perfil.objects.get_or_create(user=request.user)
    return render(request, 'usuarios/perfil.html', {'perfil': perfil})

@login_required
def editar_perfil(request):
    perfil = request.user.perfil

    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if form.is_valid():
            form.save()
            return redirect('/usuarios/perfil/')
    else:
        form = PerfilForm(instance=perfil)

    return render(request, 'usuarios/editar_perfil.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('/')