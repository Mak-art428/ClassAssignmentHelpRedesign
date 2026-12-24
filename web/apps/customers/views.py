from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import Customer

def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        contact_number = request.POST.get('contact_number')

        Customer.objects.create(
            name=name,
            email=email,
            password=make_password(password),
            contact_number=contact_number
        )

        return redirect('register')

    return render(request, 'customers/register.html')


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            customer = Customer.objects.get(email=email)

            if check_password(password, customer.password):
                request.session['customer_id'] = customer.id
                return redirect('home')

            return render(request, 'customers/login.html', {
                'error': 'Invalid password'
            })

        except Customer.DoesNotExist:
            return render(request, 'customers/login.html', {
                'error': 'Customer not found'
            })

    return render(request, 'customers/login.html')

def logout(request):
    request.session.flush()
    return redirect('home')


def profile(request):
    customer_id = request.session.get('customer_id')

    if not customer_id:
        return redirect('login')

    try:
        customer = Customer.objects.get(id=customer_id)
    except Customer.DoesNotExist:
        return redirect('login')

    return render(request, 'customers/profile.html', {
        'customer': customer
    })