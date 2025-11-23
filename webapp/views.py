from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import View, TemplateView

from webapp.models import Task
from webapp.forms import TaskForm


class TaskListView(TemplateView):
    def get(self, request, *args, **kwargs):
        tasks = Task.objects.all()
        context = {
            'tasks': tasks
        }
        return render(request, 'task_list.html', context)


class TaskDetailView(TemplateView):
    template_name = 'task_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['task'] = get_object_or_404(Task, pk=self.kwargs.get('pk'))
        return context


class TaskCreateView(View):
    def get(self, request, *args, **kwargs):
        form = TaskForm()
        return render(request, 'task_create.html', {'form': form})

    def post(self, request, *args, **kwargs):
        form = TaskForm(data=request.POST)
        if form.is_valid():
            task = Task()
            task.summary= form.cleaned_data.get('summary')
            task.description = form.cleaned_data.get('description')
            task.save()
            task.types.set(form.cleaned_data.get('types'))
            return redirect('task_detail', pk=task.id)

        return render(request, 'task_create.html', {'form': form})

class TaskUpdateView(View):
    def get(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk)
        form = TaskForm(initial={'summary': task.summary,
                                 'description': task.description,
                                 'types': task.types.all()})
        return render(request, 'task_update.html', {'form': form})

    def post(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk)
        form = TaskForm(data=request.POST)
        if form.is_valid():
            task.summary = form.cleaned_data.get('summary')
            task.description= form.cleaned_data.get('description')
            task.save()
            task.types.set(form.cleaned_data.get('types'))
            return redirect('task_detail', pk=task.id)
        return render(request, 'task_update.html', {'form': form})


class TaskDeleteView(View):
    def get(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk)
        return render(request, 'task_delete.html', {'task': task})

    def post(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        return redirect('task_list')

