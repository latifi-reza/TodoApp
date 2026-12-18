from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from todo.models import Task


def clear_task_cache(user_id):
    cache_key = f"todo_tasks_user_{user_id}"
    cache.delete(cache_key)


@receiver(post_save, sender=Task)
def task_saved(sender, instance, **kwargs):
    if instance.author_id:
        user_id = instance.author.user_id
        clear_task_cache(user_id)


@receiver(post_delete, sender=Task)
def task_deleted(sender, instance, **kwargs):
    if instance.author_id:
        user_id = instance.author.user_id
        clear_task_cache(user_id)
