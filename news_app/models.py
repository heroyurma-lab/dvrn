from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=120)

    def __str__(self):
        return self.name


class News(models.Model):
    class Status(models.TextChoices):
        PUBLISHED = "PB", "Published"
        DRAFT = "DT", "Draft"

    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250, unique=True)
    body = models.TextField()
    image = models.ImageField(upload_to='news/images/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(choices=Status.choices, default=Status.DRAFT, max_length=2)

    class Meta:
        ordering = ['-published_at']

    def __str__(self):
        return self.title
