from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import Product
from .forms import ProductForm


def home(request):
    # Лаконичный запрос, как требуется в критериях
    products_list = Product.objects.all()

    # Пагинация: по 6 товаров на страницу
    paginator = Paginator(products_list, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'catalog/home.html', {'page_obj': page_obj})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'catalog/product_detail.html', {'product': product})


def contacts(request):
    success_message = None
    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')
        print(f"Получено сообщение от {name}: {message}")
        success_message = "Спасибо! Ваше сообщение отправлено."

    return render(request, 'catalog/contacts.html', {'success_message': success_message})


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()

    return render(request, 'catalog/add_product.html', {'form': form})