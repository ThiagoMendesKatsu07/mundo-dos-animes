from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'app_site/pages/index.html')

def catalogo(request):
    return render(request, 'app_site/pages/catalogo.html')

def busca(request):
    return render(request, 'app_site/pages/busca.html')
