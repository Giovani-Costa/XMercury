from django.shortcuts import render


def view_forja(request):
    return render(request, 'salas_interativas/forja.html')
