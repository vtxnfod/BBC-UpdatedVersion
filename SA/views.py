from django.shortcuts import render, redirect
from .models import Category, Contact, New
from django.core.paginator import Paginator
from django.db.models import Q




def index(request):
    news = New.objects.all().order_by('-id')
    actual = news.filter(
        Q(title__icontains = 'beast') |
        Q(short_description__icontains = 'beast') |
        Q(description__icontains = 'beast') 
    )    
    siyosat_news = news.filter(category__slug = 'ozbekiston')
    madaniyat_news = news.filter(category__slug = 'sanat')

    ctx={
        'news':news,
        'actual':actual,
        'siyosat_news':siyosat_news,
        'category':Category.objects.filter(is_showed=True),
        'madaniyat_news':madaniyat_news,
    }
    return render(request, 'index.html', ctx)
    

def category(request, slug):
    one_cat = Category.objects.filter(slug=slug).first()
    news = New.objects.filter(category=one_cat)
    
    page = request.GET.get('page', 1)
    paginator = Paginator(news, per_page=4)
    result = paginator.get_page(page)
    
    ctx={
       "news":result,
       'page':int(page),
       'paginator':paginator,
       'one_cat':one_cat,
    }
    return render(request, 'category.html', ctx)


def contact(request):
    ctx={}
    
    return render(request, 'contact.html', ctx)

def search(request):
    ctx={}
    
    return render(request, 'search.html', ctx)

def view(request):
    ctx={}
    
    return render(request, 'view.html', ctx)
# Create your views here.
