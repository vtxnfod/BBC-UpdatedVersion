from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Contact, New
from django.core.paginator import Paginator
from django.db.models import Q
from .forms import ContactForm
from .utils import contact_message



def index(request):
    news = New.objects.all().order_by('-id')
    actual = news.filter(
        Q(title__icontains = 'beast') |
        Q(short_description__icontains = 'beast') |
        Q(description__icontains = 'beast') 
    )    
    siyosat_news = news.filter(category__slug = 'ozbekiston')
    madaniyat_news = news.filter(category__slug = 'sanat')
    categories = Category.objects.filter(is_showed=True)

    ctx={
        'news':news,
        'actual':actual,
        'siyosat_news':siyosat_news,
        'category':Category.objects.filter(is_showed=True),
        'madaniyat_news':madaniyat_news,
        'categories':categories,
    }
    return render(request, 'index.html', ctx)
    

def category(request, slug):
    one_cat = get_object_or_404(Category, slug=slug)
    categories = Category.objects.filter(is_showed=True)
    cat_news = New.objects.filter(category=one_cat).order_by('-id')

    paginator = Paginator(cat_news, per_page=4)
    page_number = request.GET.get('page', 1)
    result = paginator.get_page(page_number)
    
    ctx={
       "news":result,
       'paginator':paginator,
       'one_cat':one_cat,
       'categories':categories,
       'cat_news':cat_news,
    }
    return render(request, 'category.html', ctx)


def contact(request):
    categories = Category.objects.filter(is_showed=True)
    ctx={
            'categories':categories,
    }
    if request.POST:
        everything = request.POST
        form = ContactForm(everything)
        if form.is_valid():
            form.save()
            contact_message(everything)
            ctx['javob'] = 'Your message was sent to admins'
        else:
            ctx['Error:\n\n{}\n\n', form.errors]
        return render(request, 'contact.html', ctx)
        
    
    return render(request, 'contact.html', ctx)

def search(request):
    categories = Category.objects.filter(is_showed=True)
    ctx={}
    
    return render(request, 'search.html', ctx)

def view(request):
    categories = Category.objects.filter(is_showed=True)
    ctx={}
    
    return render(request, 'view.html', ctx)
# Create your views here.
