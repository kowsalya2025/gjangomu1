from django import forms

class OrderForm(forms.Form):
    total_amount = forms.DecimalField(max_digits=10, decimal_places=2)

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
