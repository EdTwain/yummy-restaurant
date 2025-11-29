from django.shortcuts import render, redirect
from .models import Chef, Testimonial, ContactMessage


def chefs_page(request):
    chefs = Chef.objects.all()
    return render(request, 'chefs.html', {'chefs': chefs})


def testimonials_page(request):
    testimonials = Testimonial.objects.all()
    return render(request, 'testimonials.html', {'testimonials': testimonials})


def contact_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect('contact')

    return render(request, 'contact.html')
