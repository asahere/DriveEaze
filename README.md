# DriveEaze - Ride Sharing Platform

DriveEaze is a Django-based web application designed as a platform to connect users (customers) with drivers. It features separate, role-based authentication and registration flows for both users and drivers.

## Features

- **Dual User Roles**: Separate portals and logic for regular **Users** and **Drivers**.
- **Multi-Step User Registration**: A guided two-step process for new user sign-ups (Personal details -> Profile details).
- **Driver Registration**: A single-page form for drivers to sign up with personal and document details.
- **Secure Authentication**: Utilizes Django's built-in authentication system for secure login/logout.
- **Role-Based Dashboards**: Logged-in users and drivers are redirected to their respective home pages.
- **Media File Handling**: Correctly configured to handle file uploads for driver documents (e.g., license, Aadhar).
- **Admin Panel**: Django admin is configured for easy data management by administrators.

## Tech Stack

- **Backend**: Python, Django
- **Database**: MongoDB (via Djongo)
- **Frontend**: Django Template Language, HTML

---

## Setup and Installation

Follow these steps to get the project running on your local machine.

### 1. Prerequisites

- Python 3.8+
- `pip` (Python package installer)

### 2. Clone the Repository

```bash
git clone <your-repository-url>
cd DriveEaze
```

### 3. Create a Virtual Environment

It's highly recommended to use a virtual environment to manage project dependencies.

```bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

First, create a `requirements.txt` file to lock your project's dependencies.

```bash
# Install Django if you haven't already
pip install Django

# Generate the requirements file
pip freeze > requirements.txt
```

Now, anyone cloning the project can simply run:

```bash
pip install -r requirements.txt
```

### 5. Set Environment Variables

The project is configured to use an environment variable for the `SECRET_KEY` for security.

Create a file named `.env` in the project's root directory (`d:\drive\DriveEaze\.env`) and add the following line. You can generate a new key or use the development one.

```
DJANGO_SECRET_KEY='your-super-secret-key-here'
```

### 7. Apply Database Migrations

This command creates the database schema based on your models (`UserProfile`, `DriverProfile`, etc.).

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create a Superuser

A superuser is required to access the Django admin panel.

```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 8. Run the Development Server

You're all set! Start the server with this command:

```bash
python manage.py runserver
```

The project will be available at **http://127.0.0.1:8000/**.

---

## How to Use the Application

### User (Customer) Flow
1.  **Registration**:
    -   Go to **http://127.0.0.1:8000/user_personal_reg/** to start the registration process.
    -   After submitting personal details, you will be redirected to complete your profile.
2.  **Login**: Navigate to **http://127.0.0.1:8000/user_login/** (or the root URL).
3.  **Home Page**: After a successful login, you will be redirected to `/user_home_page/`.
4.  **Logout**: Access **http://127.0.0.1:8000/logout/** to log out.

### Driver Flow
1.  **Registration**: Go to **http://127.0.0.1:8000/driver_register/** to sign up as a driver.
2.  **Login**: Navigate to **http://127.0.0.1:8000/driver_login/**.
3.  **Home Page**: After a successful login, you will be redirected to `/driver_home/`.
4.  **Logout**: Access **http://127.0.0.1:8000/logout/** to log out.

### Admin Panel
-   Access the admin panel at **http://127.0.0.1:8000/admin/**.
-   Log in with the superuser credentials you created in step 7.