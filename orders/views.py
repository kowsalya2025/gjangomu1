from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .models import Order
from .forms import OrderForm, ContactForm
import uuid

def place_order(request):
    if not request.user.is_authenticated:
        return redirect('login')  # redirect if user not logged in

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            total = form.cleaned_data['total_amount']
            user = request.user
            order_id = str(uuid.uuid4()).split('-')[0].upper()

            order = Order.objects.create(user=user, order_id=order_id, total_amount=total)

            subject = f"Order Confirmation - {order.order_id}"
            message = (f"Hello {user.username},\n\n"
                       f"Thank you for your order.\n"
                       f"Order ID: {order.order_id}\n"
                       f"Total Amount: ${order.total_amount}\n\n"
                       "We appreciate your business!")
            send_mail(subject, message, settings.EMAIL_HOST_USER, [user.email])

            return redirect('order_success')
    else:
        form = OrderForm()

    return render(request, 'orders/place_order.html', {'form': form})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            subject = f"Customer Query from {name}"
            full_message = f"From: {name} <{email}>\n\nMessage:\n{message}"

            send_mail(subject, full_message, email, [settings.ADMIN_EMAIL])

            return redirect('contact_success')
    else:
        form = ContactForm()
    return render(request, 'orders/contact.html', {'form': form})

def order_success(request):
    return render(request, 'orders/order_success.html')

def contact_success(request):
    return render(request, 'orders/contact_success.html')

from django.shortcuts import render

def home(request):
    return render(request, 'orders/home.html')
