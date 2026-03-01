from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.index, name='index'),
    path('all-news/', views.all_news, name='all_news'),
    path('news/<int:news_id>/', views.read_news, name='read_news'),
    path('category/<int:category_id>/', views.news_by_category, name='news_by_category'),
    path('categories/', views.news_by_category, name='categories'),
    path('search/', views.search_news, name='search'),
    path('search-page/', views.search_page, name='search_page'),
    # API endpoints for frontend
    path('api/categories/', views.categories_api, name='api_categories'),
    path('api/suggestions/', views.suggestions_api, name='api_suggestions'),
]
