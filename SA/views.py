from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Contact, New, Comment
from django.core.paginator import Paginator
from django.db.models import Q
from .forms import ContactForm
from .utils import contact_message, markaziy_bank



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



def search(request, pk):
    key = request.GET.get('q', '').strip()
    if not key:
        news = New.objects.all().order_by('-id')[2:6]
        return render(request, 'search.html', {'news': news})

    news = New.objects.filter(
        Q(title__icontains=key) |
        Q(short_description__icontains=key) |  
        Q(description__icontains=key) |
        Q(category__cat_name__icontains=key)
    ).order_by('-id')
    
    

    page = request.GET.get('page', 1)
    paginator = Paginator(news, per_page=2)
    result = paginator.get_page(page)

    ctx = {
        'key': key,
        'paginator': paginator,
        'news': result,
        'count': paginator.count,
    }
    return render(request, 'search.html', ctx)

def view(request, pk):
    one_new = New.objects.filter(id=pk).first()
    if not one_new:
        return redirect('main')

    if request.method == 'POST':
        user = request.POST.get('user', '').strip()
        text = request.POST.get('text', '').strip()
        parent_id = request.POST.get('parent')

        if user and text:
            parent_comment = None
            if parent_id:
                parent_comment = Comment.objects.filter(id=parent_id, new=one_new).first()

            Comment.objects.create(new=one_new,parent=parent_comment,user=user,text=text,)
            return redirect('view', pk=one_new.id)

    comments = Comment.objects.filter(new=one_new, is_subcomment=False).order_by('-id')
    total_comments = Comment.objects.filter(new=one_new).count()
    cat_news = New.objects.filter(category=one_new.category).exclude(id=one_new.id).order_by('-id')[:3]

    ctx = {
        'one_new': one_new,
        'comments': comments,
        'total_comments': total_comments,
        'cat_news': cat_news,
    }
    return render(request, 'view.html', ctx)
# Create your views here.
