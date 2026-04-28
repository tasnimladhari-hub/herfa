from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Artisan, Product
from .forms import ArtisanForm, ProductForm

# ─── HOME ────────────────────────────────────────────────
def home(request):
    artisans = Artisan.objects.all()[:6]
    products = Product.objects.all()[:6]
    return render(request, 'home.html', {'artisans': artisans, 'products': products})

# ─── AUTH ────────────────────────────────────────────────
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

# ─── ARTISAN CRUD ────────────────────────────────────────
@login_required
def artisan_list(request):
    query = request.GET.get('q', '')
    artisans = Artisan.objects.all()
    if query:
        artisans = artisans.filter(name__icontains=query) | \
                   artisans.filter(city__icontains=query) | \
                   artisans.filter(specialty__icontains=query)
    return render(request, 'artisans/artisan_list.html', {
        'artisans': artisans,
        'query': query
    })

@login_required
def artisan_add(request):
    form = ArtisanForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Artisan added successfully!')
        return redirect('artisan_list')
    return render(request, 'artisans/artisan_form.html', {'form': form, 'title': 'Add Artisan'})

@login_required
def artisan_edit(request, pk):
    artisan = get_object_or_404(Artisan, pk=pk)
    form = ArtisanForm(request.POST or None, request.FILES or None, instance=artisan)
    if form.is_valid():
        form.save()
        messages.success(request, 'Artisan updated!')
        return redirect('artisan_list')
    return render(request, 'artisans/artisan_form.html', {'form': form, 'title': 'Edit Artisan'})

@login_required
def artisan_delete(request, pk):
    artisan = get_object_or_404(Artisan, pk=pk)
    if request.method == 'POST':
        artisan.delete()
        messages.success(request, 'Artisan deleted.')
        return redirect('artisan_list')
    return render(request, 'artisans/artisan_confirm_delete.html', {'artisan': artisan})
