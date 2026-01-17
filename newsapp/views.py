from django.shortcuts import render
from django. http import HttpResponse
from .models import News,Categories
# Create your views here.
def index(request):
    cats=Categories.objects.all()
    top_story=News.objects.filter(is_top_news=True).order_by('-date')
    context={'cats':cats, 'top_story':top_story}
    return render(request,'index.html', context)


def contact(request):
    return render(request,'contact.html')

def detail_page(request):
    return render(request,'detail_page.html')

def false_page(request):
    return render(request,'false_page.html')


def footer(request):
    return render(request,'footer.html')


def navbar(request):
    return render(request,'navbar.html')
