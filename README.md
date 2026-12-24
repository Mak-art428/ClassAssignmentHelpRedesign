# Class Assignment Help

A Django-based web application that helps students submit assignment requests and manage their orders.

## Features

- Customer Registration and Login
- Customer Profile
- Assignment Order Creation
- My Orders
- Payment Record Management
- Contact and Enquiry Form
- Admin Dashboard
- Customer, Order, Payment and Enquiry Management
- Services and Pricing Management

## Technologies Used

- Python
- Django
- HTML
- CSS
- Bootstrap
- SQLite

## Project Structure

```text
ClassAssignmentHelpRedesign/
├── api/
│   ├── app_admin/
│   ├── authentication/
│   ├── enquiries/
│   └── resources/
├── web/
│   ├── apps/
│   ├── config/
│   ├── static/
│   ├── templates/
│   ├── manage.py
│   └── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Mak-art428/ClassAssignmentHelpRedesign.git
```

2. Open the web directory:

```bash
cd ClassAssignmentHelpRedesign/web
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Apply migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open in browser:

http://127.0.0.1:8000/

## Admin Panel

Admin panel URL:

http://127.0.0.1:8000/admin/

Create an admin account using:

```bash
python manage.py createsuperuser
```

## Note

The payment module currently stores payment records with a Pending status. It does not process real online payments.

This project is intended for learning and development purposes.
