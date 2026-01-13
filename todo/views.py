from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Task

# --- Authentication Logic ---

def signup(request):
    """Handles new user registration."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log the user in immediately after signup
            messages.success(request, f"Welcome, {user.username}! Your account was created.")
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


# --- Task Management Logic ---

@login_required
def home(request):
    """
    Dashboard logic:
    - Admins see all tasks from all users.
    - Normal users see only their assigned or created tasks.
    """
    if request.user.is_staff:
        # Admin View: Global access
        tasks = Task.objects.filter(is_completed=False).order_by('-updated_at')
        completed_tasks = Task.objects.filter(is_completed=True).order_by('-updated_at')
        users = User.objects.all()  # To populate the assignment dropdown
    else:
        # User View: Restricted access
        tasks = Task.objects.filter(user=request.user, is_completed=False).order_by('-updated_at')
        completed_tasks = Task.objects.filter(user=request.user, is_completed=True).order_by('-updated_at')
        users = None
    
    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks,
        'users': users
    }
    return render(request, 'home.html', context)

@login_required
def addTask(request):
    """Handles task creation and admin-to-user assignment."""
    task_text = request.POST.get('task')
    assignee_id = request.POST.get('assignee')
    
    if task_text:
        if request.user.is_staff and assignee_id:
            # Admin assigning a task to a specific user
            assignee = get_object_or_404(User, id=assignee_id)
            Task.objects.create(user=assignee, task=task_text, created_by_admin=True)
            messages.success(request, f"Task assigned to {assignee.username}.")
        else:
            # Normal user creating their own task
            Task.objects.create(user=request.user, task=task_text, created_by_admin=False)
            messages.success(request, "Task added to your list.")
    return redirect('home')

@login_required
def edit_task(request, pk):
    """
    Edit Logic:
    - Admins can edit any task.
    - Users can only edit tasks they created (not admin-assigned).
    """
    task = get_object_or_404(Task, pk=pk)
    
    if request.user.is_staff or (task.user == request.user and not task.created_by_admin):
        if request.method == 'POST':
            task.task = request.POST.get('task')
            task.save()
            messages.success(request, "Task updated successfully.")
            return redirect('home')
        return render(request, 'edit_task.html', {'get_task': task})
    
    messages.error(request, "Access Denied: You cannot edit tasks assigned by an Admin.")
    return redirect('home')

@login_required
def delete_task(request, pk):
    """
    Delete Logic:
    - Admins can delete any task.
    - Users can only delete tasks they created.
    """
    task = get_object_or_404(Task, pk=pk)
    
    if request.user.is_staff or (task.user == request.user and not task.created_by_admin):
        task.delete()
        messages.info(request, "Task has been deleted.")
    else:
        messages.error(request, "Access Denied: You cannot delete admin-assigned tasks.")
    return redirect('home')

@login_required
def mark_as_done(request, pk):
    """Universal: All users can mark their assigned tasks as done."""
    task = get_object_or_404(Task, pk=pk)
    if task.user == request.user or request.user.is_staff:
        task.is_completed = True
        task.save()
    return redirect('home')

@login_required
def mark_as_undone(request, pk):
    """Universal: All users can mark their assigned tasks as undone."""
    task = get_object_or_404(Task, pk=pk)
    if task.user == request.user or request.user.is_staff:
        task.is_completed = False
        task.save()
    return redirect('home')