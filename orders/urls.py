from django.urls import path
from . import views

urlpatterns = [
    path('place-order/', views.place_order, name='place_order'),
    path('contact/', views.contact, name='contact'),
    path('order-success/', views.order_success, name='order_success'),
    path('contact-success/', views.contact_success, name='contact_success'),
]
