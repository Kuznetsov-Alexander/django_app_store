from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    context = {
        'title': 'Home',
        'content': 'This is the home page!',
        'is_auto': True,
    }

    return render(request, 'main/index.html', context)


def about(request):
    return HttpResponse("About.")

