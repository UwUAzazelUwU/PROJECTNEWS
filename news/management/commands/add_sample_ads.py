from django.core.management.base import BaseCommand
from news.models import Advertisement


class Command(BaseCommand):
    help = 'Create sample advertisements'

    def handle(self, *args, **options):
        ads = [
            {
                'title': 'Реклама 1',
                'link': 'https://example.com',
                'image': None,
            },
            {
                'title': 'Реклама 2',
                'link': 'https://example.com',
                'image': None,
            },
            {
                'title': 'Реклама 3',
                'link': 'https://example.com',
                'image': None,
            },
            {
                'title': 'Реклама 4',
                'link': 'https://example.com',
                'image': None,
            },
        ]
        
        for ad_data in ads:
            ad, created = Advertisement.objects.get_or_create(
                title=ad_data['title'],
                defaults={'link': ad_data['link'], 'image': ad_data['image']}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created advertisement: {ad.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Advertisement already exists: {ad.title}'))
