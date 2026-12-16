from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Contact, New
from django.core.paginator import Paginator
from django.db.models import Q
from .forms import ContactForm
from .utils import contact_message, markaziy_bank
from django.http import JsonResponse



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
    one_cat = get_object_or_404(Category, slug=slug)
    cat_news = New.objects.filter(category=one_cat).order_by('-id')
    valuta_kurslari = markaziy_bank(['usd', 'eur', 'rub', 'gbp'])

    paginator = Paginator(cat_news, per_page=4)
    page_number = request.GET.get('page', 1)
    result = paginator.get_page(page_number)
    
    ctx={
       "news":result,
       'paginator':paginator,
       'one_cat':one_cat,
       'cat_news':cat_news,
       'valuta_kurslari':valuta_kurslari,
    }
    return render(request, 'category.html', ctx)

def contact(request):

    ctx={

    }
    if request.POST:
        everything = request.POST
        form = ContactForm(everything)
        if form.is_valid():
            form.save()
            contact_message(everything)
            ctx['javob'] = 'Xabaringz adminlarga j\'onatildi'
        else:
            ctx['error'] = form.errors
        return render(request, 'contact.html', ctx)
    return render(request, 'contact.html', ctx)

def search(request):
    key = request.GET.get('q', None)
    if not key:
        news = New.objects.all().order_by('-id')[2:6]
        return render(request, 'search.html', {'some_news': news})
    
    news = New.objects.filter(
        Q(title__icontains=key) |
        Q(short_description__icontains=key) |
        Q(description__icontains=key) |
        Q(category__cat_name__icontains=key) |
        Q(hashtag__icontains=key)
    )
    
    page = request.GET.get('page', 1)
    paginator = Paginator(news, per_page=2)
    result = paginator.get_page(page)

    ctx = {
        'key': key,
        'page': int(page),
        'paginator': paginator,
        'news': result,
        'count': paginator.count
    }
    return render(request, 'search.html', ctx)

def view(request, pk):
    one_new = New.objects.filter(id=pk).first()
    if not one_new:
        return redirect('main')
    cat_news = New.objects.filter(category=one_new.category).order_by('-id')
    valuta_kurslari = markaziy_bank(['usd', 'eur', 'rub', 'gbp'])
    
    
    if not one_new:
        return redirect('main')
    ctx={
        'one_new':one_new,
        'cat_news':cat_news,
        'valuta_kurslari':valuta_kurslari,
    }
    return render(request, 'view.html', ctx)


# def first_api(request):
#     result = []
#     for i in New.objects.all().order_by('-id'):
#         result.append(i.response())
#     ctx={'result':result}
#         # 'result':New.objects.all() #queryset
    
#     return JsonResponse(ctx)
# Create your views here.
