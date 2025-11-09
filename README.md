# College ERP (Django)

A minimal ERP starter suitable for MCA projects with:
- Custom user model with roles (Admin/Teacher/Student)
- Login and dashboard
- Admin panel to manage models
- Command to create initial admin user (Arif / 1234)

## Quick Start

```bash
python -m venv env
# Windows: env\Scripts\activate
# Linux/Mac: source env/bin/activate

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate

# Create initial admin (username=Arif, password=1234)
python manage.py create_initial_user

python manage.py runserver
```

Open http://127.0.0.1:8000 and log in with **Arif / 1234**.
Admin site: http://127.0.0.1:8000/admin/

> Note: The password '1234' is weak and only for demo use. Change it for real deployments.


## Admin Enhancements
- Search, filter, and inline edit **Attendance** and **Marks** directly inside a **Student**.
- CRUD for **Courses** and **Students** via Django Admin.
- Management command to set up **Teacher** role with permissions.

### Set up Teacher role
```bash
python manage.py setup_roles
# Logs:
# - Creates group 'Teachers' with Attendance/Marks permissions
# - Creates admin-enabled teacher: username=teacher1, password=teacher123
```
