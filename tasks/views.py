from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request

from .models import Task
from .serializers import TaskSerializer


@api_view(["GET", "POST"])
def router(request: Request):
    if request.method == "GET":
        return get_tasks(request)

    if request.method == "POST":
        return create_task(request)


def get_tasks(request: Request):
    tasks = Task.objects.all().values()
    return Response(list(tasks))


def create_task(request: Request):
    task = TaskSerializer(data=request.data)
    task.is_valid(raise_exception=True)
    task.save()
    print(task)
    return Response(task.data, status=201)