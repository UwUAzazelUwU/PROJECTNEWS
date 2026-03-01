from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import News, Category, Advertisement
from django.http import JsonResponse
from django.views.decorators.http import require_GET


def index(request):
    """Homepage: show latest 4 posts, random 4-6 posts, and adverts"""
    latest_posts = News.objects.order_by('-created_at')[:4]
    random_posts = News.objects.order_by('?')[:6]
    # all posts (for listing under latest)
    all_posts = News.objects.order_by('-created_at')
    adverts = Advertisement.objects.order_by('-created_at')[:4]
    categories = Category.objects.all()
    context = {
        'latest_posts': latest_posts,
        'random_posts': random_posts,
        'all_posts': all_posts,
        'adverts': adverts,
        'categories': categories,
    }
    return render(request, 'index.html', context)


def all_news(request):
    """Display all news with pagination and adverts"""
    news_list = News.objects.order_by('-created_at')
    paginator = Paginator(news_list, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    adverts = Advertisement.objects.order_by('-created_at')[:4]
    categories = Category.objects.all()
    context = {
        'news': page_obj,  # page_obj is iterable
        'page_obj': page_obj,
        'adverts': adverts,
        'categories': categories,
    }
    return render(request, 'all-news.html', context)


def news_by_category(request, category_id=None):
    """Display news filtered by category with pagination and adverts"""
    categories = Category.objects.all()
    if category_id:
        category = get_object_or_404(Category, id=category_id)
        news_list = News.objects.filter(category=category).order_by('-created_at')
    else:
        category = None
        news_list = News.objects.order_by('-created_at')
    paginator = Paginator(news_list, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    adverts = Advertisement.objects.order_by('-created_at')[:4]
    context = {
        'news': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'selected_category': category,
        'adverts': adverts,
    }
    return render(request, 'news-by-category.html', context)


def read_news(request, news_id):
    """Display single news article with related items or show not-found message"""
    try:
        news = News.objects.get(id=news_id)
    except News.DoesNotExist:
        # render a simple page with message and link back to all news
        return render(request, 'news-not-found.html', {})
    # show latest 4 posts in same category excluding current
    related_news = News.objects.filter(category=news.category).exclude(id=news_id).order_by('-created_at')[:4]
    context = {
        'news': news,
        'related_news': related_news,
    }
    return render(request, 'read-news.html', context)


def search_news(request):
    """Search news by keyword"""
    query = request.GET.get('q', '')
    if query:
        news_list = News.objects.filter(title__icontains=query) | News.objects.filter(content__icontains=query)
    else:
        news_list = News.objects.none()
    # apply pagination similar to all-news
    paginator = Paginator(news_list.order_by('-created_at'), 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    adverts = Advertisement.objects.order_by('-created_at')[:4]
    context = {
        'news': page_obj,
        'query': query,
        'adverts': adverts,
        'page_obj': page_obj,
    }
    return render(request, 'search-results.html', context)


def search_page(request):
    """Search page"""
    adverts = Advertisement.objects.order_by('-created_at')[:4]
    return render(request, 'search.html', {'adverts': adverts})


@require_GET
def categories_api(request):
    """Return list of categories as JSON"""
    cats = list(Category.objects.values('id', 'name').order_by('name'))
    return JsonResponse({'categories': cats})


@require_GET
def suggestions_api(request):
    """Return search suggestions (titles) as JSON"""
    q = request.GET.get('q', '').strip()
    suggestions = []
    if q:
        qs = News.objects.filter(title__icontains=q).order_by('-created_at')[:8]
        suggestions = list(qs.values('id', 'title'))
    return JsonResponse({'suggestions': suggestions})
