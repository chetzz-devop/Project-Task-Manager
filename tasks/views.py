from django.shortcuts import render, redirect
from .models import Project, Task
from .forms import AddProject, AddTask
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.views.generic import DeleteView, UpdateView
from django.urls import reverse_lazy


def viewpage(request):
    projects = Project.objects.all()

    projectform = AddProject()
    status_counts = Task.objects.values(
        'status').annotate(total=Count('status'))
    print(status_counts)
    context = {
        'projectform': projectform,
        'status_counts': status_counts,

    }
    if request.method == 'POST':
        projectform = AddProject(request.POST)
        if projectform.is_valid():
            # 1. Save the form and get the project object instance
            new_project = projectform.save()

            # 2. Redirect passing the ID of the new project
            # The argument name 'id' must match the name in your urls.py path
            return redirect('addtask', project_id=new_project.id)

    return render(request, 'myapp/viewpage.html', context)


def Addtask(request, project_id):  # Pass the project ID
    project = get_object_or_404(Project, id=project_id)
    if request.method == 'POST':
        form = AddTask(request.POST)
        if form.is_valid():
            new_task = form.save(commit=False)
            new_task.project = project  # Manually link the project
            new_task.save()
            return redirect('viewpage')
    else:
        form = AddTask()
    return render(request, 'myapp/addtask.html', {'form': form, 'project': project})


def displayTaskProject(request):
    projects = Project.objects.all()

    context = {
        'projects': projects,

    }
    return render(request, 'myapp/displayTaskProject.html', context)


def editproject(request, id):
    # Use get_object_or_404 to handle invalid IDs gracefully
    project = get_object_or_404(Project, id=id)

    if request.method == 'POST':
        form = AddProject(request.POST, instance=project)
        if form.is_valid():
            form.save()
            # Redirect to the project list or dashboard
            return redirect('displayTaskProject')
    else:
        # Pre-fill form with the existing project instance
        form = AddProject(instance=project)

    # This must be outside the POST block so it runs for both GET and invalid POSTs
    return render(request, 'myapp/edit.html', {'form': form})


class Deleteproject(DeleteView):
    model = Project
    template_name = 'myapp/delete.html'
    success_url = reverse_lazy('displayTaskProject')


class updatetask(UpdateView):
    model = Task
    form_class = AddTask  # Use form_class, NOT fields
    template_name = 'myapp/updatetask.html'

    # Optional: If you want to redirect after success
    def get_success_url(self):
        return reverse_lazy('displayTaskProject')


class Deletetask(DeleteView):
    model = Task
    template_name = 'myapp/deletetask.html'
    success_url = reverse_lazy('displayTaskProject')
