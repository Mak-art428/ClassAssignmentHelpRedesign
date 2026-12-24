from django.shortcuts import render, redirect
from .forms import PaymentForm
from .models import Payment
from apps.orders.models import Order


def make_payment(request):
    customer_id = request.session.get('customer_id')

    if not customer_id:
        return redirect('login')

    customer_orders = Order.objects.filter(customer_id=customer_id)

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        form.fields['order'].queryset = customer_orders

        if form.is_valid():
            payment = form.save(commit=False)
            payment.customer_id = customer_id
            payment.payment_status = 'Pending'
            payment.save()

            return redirect('payment_success')
    else:
        form = PaymentForm()
        form.fields['order'].queryset = customer_orders

    return render(request, 'payments/make_payment.html', {
        'form': form
    })


def payment_success(request):
    return render(request, 'payments/payment_success.html')