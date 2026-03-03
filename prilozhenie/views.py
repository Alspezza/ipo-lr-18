from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Bucket, BucketElem
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from django.contrib import messages



def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Аккаунт успешно создан! Теперь вы можете войти.')
            return redirect('product_login')
    else:
        form = UserCreationForm()
    
    return render(request, 'register.html', {'form': form})


def product_login(request):
    if request.user.is_authenticated:
        return redirect('products.html') 
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Добро пожаловать, {username}!')
            next_page = request.GET.get('next', 'home')
            return redirect(next_page)
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
            return render(request, 'product_login.html')
    
    return render(request, 'product_login.html')






def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'detail.html', {'product': product})

@login_required 
def cart_view(request):
    bucket, created = Bucket.objects.get_or_create(user=request.user)
    return render(request, 'cart.html', {'bucket': bucket})

@login_required
def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    bucket, _ = Bucket.objects.get_or_create(user=request.user)
    item, created = BucketElem.objects.get_or_create(bucket=bucket, product=product, defaults={'amount': 1})
    if not created:
        item.amount += 1
        item.save()
    return redirect('prilozhenie:cart_view')


def cart_remove(request, item_id):
    item = get_object_or_404(BucketElem, id=item_id)
    item.delete()
    return redirect('prilozhenie:cart_view')


def cart_update(request, item_id):
    item = get_object_or_404(BucketElem, id=item_id)
    new_amount = request.POST.get('amount')
    if new_amount:
        item.amount = int(new_amount)
        item.save()
    return redirect('prilozhenie:cart_view')
