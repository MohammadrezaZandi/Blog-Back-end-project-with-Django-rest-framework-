from django.db import models
from django.utils.text import slugify
from django.contrib.auth import get_user_model

User = get_user_model()

class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.CharField(max_length=150)
    avatar = models.ImageField(upload_to='uploads/avatar/', blank=True)

    def __str__(self):
        return self.user.username


class Category(models.Model):
    name = models.CharField(max_length=100, blank=False)
    slug = models.SlugField(unique=True,blank=True,help_text='Just if you want to have different url fill it')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args,**kwargs)

    def __str__(self):
        return self.name


class Post(models.Model):
    class StatusChoices(models.TextChoices):
        Published = 'PUBLISHED'
        Pending = 'PENDING'
        Rejected = 'REJECTED'
        Deleted = 'DELETED'

    title = models.CharField(max_length=150, blank=False)
    content = models.TextField(blank=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    slug = models.SlugField(unique=True ,blank=True,help_text='Just if you want to have different url fill it')
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='uploads/post/', blank=True)
    status = models.CharField(max_length=15, choices=StatusChoices.choices, default=StatusChoices.Pending)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args,**kwargs)

    def __str__(self):
        return f'{self.title} by {self.author}'
