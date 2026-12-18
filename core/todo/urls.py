from django.urls import path, include

from todo.views import (
    Tasklist,
    TaskCreate,
    DeleteView,
    TaskDone,
    TaskUpdate,
)

app_name = "todo"

urlpatterns = [
    path("", Tasklist.as_view(), name="task_list"),

    path("create/", TaskCreate.as_view(), name="create_task"),

    path("delete/<int:pk>/", DeleteView.as_view(), name="delete_task"),

    path("done/<int:pk>/", TaskDone.as_view(), name="done_task"),

    path("edit/<int:pk>/", TaskUpdate.as_view(), name="update_task"),

    path("api/v1/", include("todo.api.v1.urls")),
]
