from django.core.cache import cache
from .models import Category, New  # замените News на точное имя вашей модели новостей
from .utils import markaziy_bank

def every_page(request):
    categories = Category.objects.filter(is_showed=True)
    actual = New.objects.order_by('-created_at')[:5]
    valutalar = markaziy_bank(['usd', 'eur', 'rub'])

    return {
        'categories': categories,
        'category': categories,
        'actual': actual,
        'valutalar': valutalar,
    }
