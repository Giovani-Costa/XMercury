from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
from .forms import cadastroForm

def registro_view(request):
    if request.method == 'POST':
        form = cadastroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = cadastroForm()
    return render(request, 'login/cadastro.html', {'form': form})

class CustomLoginView(LoginView):
    template_name = 'login/login.html'