from django.shortcuts import redirect, get_object_or_404
from django.views import View
from django.views.generic.list import ListView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

from todo.models import Task, Status


class Tasklist(LoginRequiredMixin, ListView):
    model = Task
    context_object_name = "tasks"
    template_name = "todo/list_task.html"

    def get_queryset(self):
        return self.model.objects.filter(author=self.request.user.id)


class TaskCreate(LoginRequiredMixin, CreateView):
    model = Task
    fields = ["title", "description", "status"]
    success_url = reverse_lazy("todo:task_list")

    def form_valid(self, form):
        form.instance.author_id = self.request.user.id
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tasks"] = Status.objects.all()
        return context


class DeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    context_object_name = "task"
    success_url = reverse_lazy("todo:task_list")


class TaskDone(LoginRequiredMixin, View):

    def get(self, request, pk):
        task = get_object_or_404(
            Task,
            pk=pk,
            author__user=request.user
        )

        completed_status = get_object_or_404(
            Status,
            name="Completed"
        )

        task.status = completed_status
        task.save(update_fields=["status"])

        return redirect("todo:task_list")
class TaskUpdate(LoginRequiredMixin, UpdateView):
    template_name_suffix = "_update"
    model = Task
    fields = ["title", "description", "status"]
    success_url = reverse_lazy("todo:task_list")

    def form_valid(self, form):
        return super(TaskUpdate, self).form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tasks"] = Status.objects.all()
        return context
