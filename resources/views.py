from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Material, Category
from .forms import MaterialForm, CategoryForm
from .auth_forms import CustomUserCreationForm
from django.db.models import Q


def user_login(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('index')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'resources/login.html')


def user_signup(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome!')
            return redirect('index')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserCreationForm()

    return render(request, 'resources/signup.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('index')


def index(request):
    query = request.GET.get('q')
    category_id = request.GET.get('category')

    materials = Material.objects.all().order_by('-uploaded_at')

    if query:
        materials = materials.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    if category_id:
        materials = materials.filter(category_id=category_id)

    categories = Category.objects.all()
    return render(request, 'resources/index.html', {
        'materials': materials,
        'categories': categories,
    })


def material_detail(request, pk):
    material = get_object_or_404(Material, pk=pk)
    return render(request, 'resources/material_detail.html', {
        'material': material
    })


@login_required
def create_material(request):
    if request.method == 'POST':
        form = MaterialForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Material created successfully!')
            return redirect('index')
    else:
        form = MaterialForm()

    return render(request, 'resources/material_form.html', {
        'form': form,
        'title': 'Create New Material'
    })


@login_required
def update_material(request, pk):
    material = get_object_or_404(Material, pk=pk)

    if request.method == 'POST':
        form = MaterialForm(request.POST, request.FILES, instance=material)
        if form.is_valid():
            form.save()
            messages.success(request, 'Material updated successfully!')
            return redirect('material_detail', pk=material.pk)
    else:
        form = MaterialForm(instance=material)

    return render(request, 'resources/material_form.html', {
        'form': form,
        'title': 'Edit Material',
        'material': material
    })


@login_required
def delete_material(request, pk):
    material = get_object_or_404(Material, pk=pk)

    if request.method == 'POST':
        material.delete()
        messages.success(request, 'Material deleted successfully!')
        return redirect('index')

    return render(request, 'resources/material_confirm_delete.html', {
        'material': material
    })


@login_required
def update_category(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('index')
    else:
        form = CategoryForm(instance=category)

    return render(request, 'resources/category_form.html', {
        'form': form,
        'title': 'Edit Category',
        'category': category
    })


@login_required
def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully!')
            return redirect('index')
    else:
        form = CategoryForm()

    return render(request, 'resources/category_form.html', {
        'form': form,
        'title': 'Create New Category'
    })


@login_required
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully!')
        return redirect('index')

    return render(request, 'resources/category_confirm_delete.html', {
        'category': category
    })
