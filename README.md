
# MyToDo: Role-Based Django Todo Application

A Multi-user task management system built with Django. It features a sophisticated permission model that distinguishes between regular users and administrators, ensuring a secure and managed workflow.

---

## 🚀 Key Features

* **Role-Based Access Control (RBAC)**:
* **Admins**: Global visibility of all user tasks, ability to assign tasks to specific users, and full CRUD permissions.
* **Users**: Can manage their own tasks and mark admin-assigned tasks as done, but cannot edit or delete tasks assigned by an administrator.

* **Security Middleware**:
* **Unauthorized Access Protection**: Redirects non-staff users from `/admin` to the login page with custom error toasts.

* **Authentication Suite**:
* Customized Sign-up with **Password Confirmation**.

* **Modern UI/UX**:
* Styled with **Bootswatch Lux** (Bootstrap 5).
* FontAwesome 6 icons.

---

## ⚙️ Installation & Setup

To run this project locally, follow these steps:

### 1. Clone the Repository

```bash
git clone https://github.com/Jaydev361/django-todo-app.git
cd django-todo-app

```

### 2. Set Up Virtual Environment

```bash
python -m venv env
# Windows
env\Scripts\activate
# Mac/Linux
source env/bin/activate

```

### 3. Install Requirements

```bash
pip install -r requirements.txt

```

### 4. Database Initialization

```bash
python manage.py makemigrations
python manage.py migrate

```

### 5. Create Administrative Account

```bash
python manage.py createsuperuser

```

### 6. Start the Application

```bash
python manage.py runserver

```

Navigate to `http://127.0.0.1:8000/` in your browser.

---

## 🛡️ Permission Logic Summary

| Action | Normal User (Own Task) | Normal User (Admin Assigned) | Admin User |
| --- | --- | --- | --- |
| **Mark Done/Undone** | ✅ | ✅ | ✅ |
| **Edit Description** | ✅ | ❌ | ✅ |
| **Delete Task** | ✅ | ❌ | ✅ |
| **Assign Tasks** | ❌ | ❌ | ✅ |

---

## 📬 Contact

**Jaydev** - [Your GitHub Profile](https://github.com/Jaydev361)

---
