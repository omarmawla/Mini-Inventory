from django.shortcuts import render, redirect
from django.db.models import Q, F
from django.contrib import messages
from decimal import Decimal, InvalidOperation
from .models import Category, Product, StockMovement
from django.db import transaction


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

def stock_movement(request):
    products = Product.objects.all()

    if request.method == 'POST':
        product_id = request.POST.get('product')
        movement_type = request.POST.get('movement_type')
        reference_note = request.POST.get('reference_note', '')

        try:
            quantity = int(request.POST.get('quantity', 0))
            product = Product.objects.get(id=product_id)

        except (ValueError, TypeError, Product.DoesNotExist):
            messages.error(request, 'Invalid product or quantity.')
            return redirect('stock_movement')

        if quantity < 1:
            messages.error(request, 'Quantity must be at least 1.')
            return redirect('stock_movement')

        if movement_type not in ['IN', 'OUT']:
            messages.error(request, 'Invalid movement type.')
            return redirect('stock_movement')

        if len(reference_note) > 200:
            messages.error(request, 'Reference note is too long.')
            return redirect('stock_movement')

        with transaction.atomic():

            if movement_type == 'IN':
                Product.objects.filter(id=product.id).update(
                    current_stock=F('current_stock') + quantity
                )

            else:
                updated = Product.objects.filter(
                    id=product.id,
                    current_stock__gte=quantity
                ).update(
                    current_stock=F('current_stock') - quantity
                )

                if not updated:
                    messages.error(request, 'Insufficient stock.')
                    return redirect('stock_movement')

            StockMovement.objects.create(
                product=product,
                movement_type=movement_type,
                quantity=quantity,
                reference_note=reference_note
            )

        messages.success(request, 'Stock movement recorded successfully.')
        return redirect('movement_ledger')

    return render(request, 'stock_movement.html', {
        'products': products
    })