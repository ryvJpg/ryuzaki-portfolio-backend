from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.core.mail import send_mail
from django.conf import settings
from .models import ContactMessage
import json


@csrf_exempt
@require_http_methods(["POST"])
def contact_submit(request):
    """
    Handle contact form submissions.
    Accepts JSON data with name, email, and message fields.
    """
    try:
        # Parse JSON data from request body
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message = data.get('message', '').strip()

        # Validate required fields
        if not name:
            return JsonResponse({'success': False, 'error': 'Name is required'}, status=400)
        if not email:
            return JsonResponse({'success': False, 'error': 'Email is required'}, status=400)
        if not message:
            return JsonResponse({'success': False, 'error': 'Message is required'}, status=400)

        # Validate email format (basic check)
        if '@' not in email or '.' not in email:
            return JsonResponse({'success': False, 'error': 'Invalid email format'}, status=400)

        # Save to database
        contact_message = ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        # Optionally send email notification
        if settings.EMAIL_HOST_USER and settings.EMAIL_HOST_PASSWORD:
            try:
                send_mail(
                    subject=f'New Contact Form Submission from {name}',
                    message=f'''
Name: {name}
Email: {email}

Message:
{message}
                    ''',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.DEFAULT_FROM_EMAIL],
                    fail_silently=False,
                )
            except Exception as e:
                # Log error but don't fail the request if email fails
                print(f"Email sending failed: {str(e)}")

        return JsonResponse({
            'success': True,
            'message': 'Thank you for your message! I\'ll get back to you soon.'
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON data'}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'error': f'An error occurred: {str(e)}'}, status=500)
