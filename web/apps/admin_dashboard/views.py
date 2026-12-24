from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from apps.customers.models import Customer
from apps.orders.models import Order


@staff_member_required
def dashboard(request):
    total_customers = Customer.objects.count()
    total_orders = Order.objects.count()

    return render(request, 'admin_dashboard/dashboard.html', {
        'total_customers': total_customers,
        'total_orders': total_orders
    })
