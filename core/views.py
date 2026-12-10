
from django.shortcuts import render, redirect
from .models import Project
from .forms import ProjectForm


def home(request):
    return render(request, 'core/home.html')


def dashboard(request):

    projects = Project.objects.all()

    context = {
        'total_projects': projects.count(),
        'active_projects': projects.filter(
            status='active'
        ).count(),
        'completed_projects': projects.filter(
            status='completed'
        ).count(),
        'recent_projects': projects.order_by(
            '-created_at'
        )[:5],
    }

    return render(
        request,
        'core/dashboard.html',
        context
    )


def project_list(request):

    projects = Project.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'core/project_list.html',
        {'projects': projects}
    )


def project_create(request):

    if request.method == 'POST':

        form = ProjectForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('project_list')

    else:
        form = ProjectForm()

    return render(
        request,
        'core/project_form.html',
        {'form': form}
    )
