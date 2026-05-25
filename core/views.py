from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .models import Service, Testimonial


def home(request):
    featured_services = Service.objects.filter(is_featured=True)[:6]
    testimonials = Testimonial.objects.filter(is_active=True)[:6]
    context = {
        'featured_services': featured_services,
        'testimonials': testimonials,
    }
    return render(request, 'core/home.html', context)


def about(request):
    return render(request, 'core/about.html')


def services(request):
    europe_services = Service.objects.filter(region='europe')
    uk_services = Service.objects.filter(region='uk')
    usa_services = Service.objects.filter(region='usa')
    general_services = Service.objects.filter(region='general')
    context = {
        'europe_services': europe_services,
        'uk_services': uk_services,
        'usa_services': usa_services,
        'general_services': general_services,
    }
    return render(request, 'core/services.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                '✅ Thank you! Your message has been sent. '
                'We will contact you via WhatsApp or email shortly.'
            )
            return redirect('contact')
        else:
            messages.error(request, '❌ Please correct the errors below.')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})


def privacy_policy(request):
    return render(request, 'core/privacy_policy.html')


def terms_conditions(request):
    return render(request, 'core/terms.html')


def faq(request):
    return render(request, 'core/faq.html')


def how_it_works(request):
    return render(request, 'core/how_it_works.html')

def privacy_policy(request):
    return render(request, 'core/privacy_policy.html')

def terms_conditions(request):
    return render(request, 'core/terms.html')