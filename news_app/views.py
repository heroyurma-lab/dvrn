from django.shortcuts import render, get_object_or_404
from .models import News, Category

def news_list(request):
    news = News.objects.order_by('-created_at')
    return render(request, 'news/list.html', {'news': news})

def news_detail(request, slug):
    news_item = get_object_or_404(News, slug=slug)
    return render(request, 'news/detail.html', {'news': news_item})
