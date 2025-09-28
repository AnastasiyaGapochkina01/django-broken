from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Post(models.Model):
    POST_TYPE = [
        ('workout', 'Тренировка'),
        ('article', 'Статья'),
    ]
    
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="URL")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    post_type = models.CharField(max_length=10, choices=POST_TYPE, default='article', verbose_name="Тип записи")
    content = models.TextField(verbose_name="Содержание")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    published_date = models.DateTimeField(null=True, blank=True, verbose_name="Дата публикации")
    is_published = models.BooleanField(default=False, verbose_name="Опубликовано")
    
    class Meta:
        ordering = ['-created_date']
        verbose_name = "Запись"
        verbose_name_plural = "Записи"
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})

class AboutPage(models.Model):
    content = models.TextField(verbose_name="Содержание страницы")
    updated = models.DateTimeField(auto_now=True, verbose_name="Обновлено")
    
    class Meta:
        verbose_name = "Страница 'Обо мне'"
        verbose_name_plural = "Страница 'Обо мне'"
    
    def __str__(self):
        return "Страница 'Обо мне'"
    
    def save(self, *args, **kwargs):
        if not self.pk and AboutPage.objects.exists():
            raise ValidationError('Может существовать только одна страница "Обо мне"')
        return super().save(*args, **kwargs)
