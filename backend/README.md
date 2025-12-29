# Portfolio Backend (Django)

Backend API for handling contact form submissions from the portfolio website.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py migrate
```

3. Create a superuser (optional, for admin access):
```bash
python manage.py createsuperuser
```

4. Start the development server:
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/api/contact/`

## API Endpoint

### POST /api/contact/

Submit a contact form message.

**Request Body (JSON):**
```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "message": "Hello, I'm interested in working with you!"
}
```

**Success Response (201):**
```json
{
    "success": true,
    "message": "Thank you for your message! I'll get back to you soon."
}
```

**Error Response (400/500):**
```json
{
    "success": false,
    "error": "Error message here"
}
```

## Email Configuration

To enable email notifications, update the following settings in `portfolio_backend/settings.py`:

- `EMAIL_HOST_USER`: Your email address
- `EMAIL_HOST_PASSWORD`: Your email password or app-specific password
- `DEFAULT_FROM_EMAIL`: Your email address

For Gmail, you'll need to use an app-specific password instead of your regular password.

## Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/` to view all contact messages.

## CORS Configuration

The backend is configured to accept requests from:
- `http://localhost:8000`
- `http://127.0.0.1:8000`
- `http://localhost:5500` (Live Server extension)

To add more origins, update `CORS_ALLOWED_ORIGINS` in `portfolio_backend/settings.py`.
