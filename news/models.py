from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='news')
    image = models.ImageField(
        upload_to='news_images/',
        blank=True,
        null=True,
        help_text='Upload a thumbnail image for the news article.'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        verbose_name = "News"
        verbose_name_plural = "News"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def image_or_placeholder(self):
        """Return image URL or the default placeholder if none supplied."""
        if self.image and hasattr(self.image, 'url'):
            return self.image.url
        # fallback to static path; templates will use {% static %}
        return '/static/img/gray-template.png'


class Advertisement(models.Model):
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='ads/', blank=True, null=True)
    link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Advertisement"
        verbose_name_plural = "Advertisements"
        ordering = ['-created_at']

    def __str__(self):
        return self.title or f"Ad {self.id}"

    @property
    def image_or_placeholder(self):
        if self.image and hasattr(self.image, 'url'):
            return self.image.url
        return '/static/img/gray-template.png'
