from django.shortcuts import render, redirect




def index(request):
    ctx={}
    
    return render(request, 'index.html', ctx)
    

def category(request):
    ctx={}
    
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
