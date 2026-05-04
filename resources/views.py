from django.shortcuts import render
from .models import Material, Category
from django.db.models import Q

def index(request):
    query = request.GET.get('q')
    category_id = request.GET.get('category')
    
    materials = Material.objects.all().order_by('-uploaded_at')

    # Advanced Search Logic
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