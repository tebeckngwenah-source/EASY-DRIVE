from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.utils import timezone


def send_contact_emails(contact_data):
    """
    Sends two emails when contact form is submitted:
    1. Notification email to Easy_Drive admin
    2. Confirmation email to the client
    """

    timestamp = timezone.now().strftime("%B %d, %Y at %I:%M %p UTC")

    context = {
        'name': contact_data.get('name', ''),
        'email': contact_data.get('email', ''),
        'phone': contact_data.get('phone', ''),
        'country': contact_data.get('country', ''),
        'service': contact_data.get('service', ''),
        'message': contact_data.get('message', ''),
        'timestamp': timestamp,
    }

    # ============================================
    # EMAIL 1: NOTIFY ADMIN (Easy_Drive receives)
    # ============================================
    try:
        admin_subject = f"🔔 New Client Inquiry from {context['name']} — Easy_Drive"
        admin_html = render_to_string(
            'core/emails/admin_notification.html',
            context
        )
        admin_text = f"""
NEW CONTACT FORM SUBMISSION — EASY_DRIVE
=========================================
Name:     {context['name']}
Email:    {context['email']}
Phone:    {context['phone'] or 'Not provided'}
Country:  {context['country'] or 'Not provided'}
Service:  {context['service'] or 'Not specified'}
Date:     {timestamp}

MESSAGE:
{context['message']}

=========================================
Reply via WhatsApp: https://wa.me/{context['phone']}
Reply via Email: {context['email']}
"""
        admin_email = EmailMultiAlternatives(
            subject=admin_subject,
            body=admin_text,
            from_email=f"Easy_Drive Website <{settings.EMAIL_HOST_USER}>",
            to=[settings.ADMIN_EMAIL],
            reply_to=[context['email']],
        )
        admin_email.attach_alternative(admin_html, "text/html")
        admin_email.send(fail_silently=False)

    except Exception as e:
        print(f"[Easy_Drive] Admin notification email failed: {e}")

    # ============================================
    # EMAIL 2: CONFIRMATION TO CLIENT
    # ============================================
    try:
        client_subject = "✅ We Received Your Message — Easy_Drive"
        client_html = render_to_string(
            'core/emails/client_confirmation.html',
            context
        )
        client_text = f"""
Dear {context['name']},

Thank you for contacting Easy_Drive!

We have successfully received your message and our professional team 
is already reviewing your inquiry.

YOUR SUBMISSION SUMMARY:
- Name: {context['name']}
- Email: {context['email']}
- Phone: {context['phone'] or 'Not provided'}
- Country: {context['country'] or 'Not provided'}
- Service: {context['service'] or 'Not specified'}
- Submitted: {timestamp}

WHAT HAPPENS NEXT:
1. Our team reviews your inquiry carefully
2. We contact you within 24 hours via WhatsApp or email
3. We guide you through your document process professionally

For FASTER assistance, contact us on WhatsApp:
+1 (614) 896-4289
https://wa.me/16148964289

Easy_Drive — Fast • Secure • Professional • Convenient
"""
        client_email = EmailMultiAlternatives(
            subject=client_subject,
            body=client_text,
            from_email=f"Easy_Drive <{settings.EMAIL_HOST_USER}>",
            to=[context['email']],
        )
        client_email.attach_alternative(client_html, "text/html")
        client_email.send(fail_silently=False)

    except Exception as e:
        print(f"[Easy_Drive] Client confirmation email failed: {e}")