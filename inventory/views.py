from django.shortcuts import render, redirect
from django.db.models import Q, F
from django.contrib import messages
from decimal import Decimal, InvalidOperation
from .models import Category, Product, StockMovement


def dashboard(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    search = request.GET.get('search', '')
    category = request.GET.get('category', '')
    low_stock = request.GET.get('low_stock', '')

    if search:
        products = products.filter(
            Q(name__icontains=search) |
            Q(sku__icontains=search)
        )

    if category:
        products = products.filter(category_id=category)

    if low_stock:
        products = products.filter(
            current_stock__lte=F('reorder_level')
        )

    context = {
        'products': products,
        'categories': categories,
        'search': search,
        'selected_category': category,
        'low_stock': low_stock,
    }

    return render(request, 'dashboard.html', context)


def add_product(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        sku = request.POST.get('sku', '').strip()
        name = request.POST.get('name', '').strip()
        category = request.POST.get('category')
        unit_price = request.POST.get('unit_price')
        reorder_level = request.POST.get('reorder_level')

        if not sku or not name:
            messages.error(request, 'Please fill all required fields.')

        elif Product.objects.filter(sku=sku).exists():
            messages.error(request, 'SKU already exists.')

        elif not Category.objects.filter(id=category).exists():
            messages.error(request, 'Please select a valid category.')

        else:
            try:
                price = Decimal(unit_price)
                level = int(reorder_level)

                if not price.is_finite() or price <= 0:
                    messages.error(request, 'Price must be greater than zero.')

                elif level < 0:
                    messages.error(request, 'Invalid reorder level.')

                elif price >= Decimal('100000000') or price != price.quantize(Decimal('0.01')):
                    messages.error(request, 'Invalid price format.')

                else:
                    Product.objects.create(
                        sku=sku,
                        name=name,
                        category_id=category,
                        unit_price=price,
                        reorder_level=level
                    )

                    messages.success(request, 'Product added successfully.')
                    return redirect('dashboard')

            except (ValueError, InvalidOperation, TypeError):
                messages.error(request, 'Please enter valid numbers.')

    return render(request, 'add_product.html', {
        'categories': categories
    })


def movement_ledger(request):
    movements = StockMovement.objects.all().order_by('-created_at')
    movement_type = request.GET.get('type', '')

    if movement_type in ['IN', 'OUT']:
        movements = movements.filter(movement_type=movement_type)

    return render(request, 'movement_ledger.html', {
        'movements': movements,
        'selected_type': movement_type
    })