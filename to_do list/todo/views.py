from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm


def task_list(request):
    """Display list of all tasks with optional filtering."""
    filter_type = request.GET.get('filter', 'all')
    
    if filter_type == 'completed':
        tasks = Task.objects.filter(completed=True)
    elif filter_type == 'pending':
        tasks = Task.objects.filter(completed=False)
    else:
        tasks = Task.objects.all()
    
    context = {
        'tasks': tasks,
        'filter_type': filter_type,
    }
    return render(request, 'todo/task_list.html', context)


def task_detail(request, pk):
    """Display details of a single task."""
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'todo/task_detail.html', {'task': task})


def task_create(request):
    """Create a new task."""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    
    return render(request, 'todo/task_form.html', {'form': form, 'form_title': 'Create New Task'})


def task_update(request, pk):
    """Update an existing task."""
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'todo/task_form.html', {'form': form, 'form_title': 'Update Task'})


def task_delete(request, pk):
    """Delete a task."""
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    
    return render(request, 'todo/task_confirm_delete.html', {'task': task})
