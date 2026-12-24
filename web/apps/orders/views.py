from django.shortcuts import render, redirect
from .forms import OrderForm


def create_order(request):
    customer_id = request.session.get('customer_id')

    if not customer_id:
        return redirect('login')

    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            order = form.save(commit=False)
            from apps.customers.models import Customer
            order.customer = Customer.objects.get(id=customer_id)
            order.save()
            return redirect('my_orders')
    else:
        form = OrderForm()

    return render(request, 'orders/create_order.html', {'form': form})

def my_orders(request):
    customer_id = request.session.get('customer_id')

    if not customer_id:
        return redirect('login')

    from .models import Order
    orders = Order.objects.filter(customer_id=customer_id).order_by('-created_at')

    return render(request, 'orders/my_orders.html', {
        'orders': orders
    })