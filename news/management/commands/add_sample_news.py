from django.core.management.base import BaseCommand
from news.models import Category, News
from datetime import datetime, timedelta


class Command(BaseCommand):
    help = 'Create sample news articles'

    def handle(self, *args, **options):
        # Create categories if they don't exist
        categories_list = ['Политика', 'Спорт', 'Технология', 'Культура', 'Экономика']
        categories = {}
        
        for cat_name in categories_list:
            cat, created = Category.objects.get_or_create(name=cat_name)
            categories[cat_name] = cat
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {cat_name}'))
        
        # Create sample news
        news_items = [
            {
                'title': '12уиця3а',
                'content': 'Это первая новость. Содержит интересную информацию о последних событиях.',
                'category': 'Политика',
            },
            {
                'title': 'дфиедфые',
                'content': 'Вторая новость представляет важную информацию из мира спорта.',
                'category': 'Спорт',
            },
            {
                'title': 'testestset',
                'content': 'Третья новость раскрывает новые технологические достижения.',
                'category': 'Технология',
            },
            {
                'title': '12уиця3а',
                'content': 'Четвертая новость обсуждает интересные культурные события.',
                'category': 'Культура',
            },
            {
                'title': 'Новости экономики',
                'content': 'Пятая новость освещает экономические новости и тренды.',
                'category': 'Экономика',
            },
            {
                'title': 'Политический анализ',
                'content': 'Детальный анализ последних политических событий в стране.',
                'category': 'Политика',
            },
            {
                'title': 'Спортивные достижения',
                'content': 'Новые рекорды и достижения в мире спорта этой недели.',
                'category': 'Спорт',
            },
            {
                'title': 'Инновационные решения',
                'content': 'Программисты представили новое приложение для решения актуальных проблем.',
                'category': 'Технология',
            },
        ]
        
        for idx, item in enumerate(news_items):
            # Create news with different created_at times
            created_at = datetime.now() - timedelta(days=idx)
            
            news, created = News.objects.get_or_create(
                title=item['title'],
                defaults={
                    'content': item['content'],
                    'category': categories[item['category']],
                    'created_at': created_at,
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created news: {item["title"]}'))
            else:
                self.stdout.write(self.style.WARNING(f'News already exists: {item["title"]}'))
