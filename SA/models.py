from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from SA.auth.models import User, Otp


def THEME_CONTACT_CHOICES():
    return [
        ('send_new', 'Yangilik yuborish'),
        ('ad', 'Reklama joylashtirish'),
        ('partner', 'Hamkorlik taklifi'),
        ('other', 'Boshqa'),
    ]


class Category(models.Model):
    cat_name = models.CharField(max_length=40, verbose_name='Category name')
    slug = models.CharField(max_length=40, editable=True, null=False, blank=False, verbose_name='Slug')
    is_showed = models.BooleanField(default=True, verbose_name='Saytda korinadi', null=False, blank=False)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "1. Categories"

    def __str__(self):
        return self.cat_name

    def response(self, with_news=False):
        data = {
            'id': self.id,
            'cat_name': self.cat_name,
            'slug': self.slug,
            'is_showed': '❌ Ko\'rinmaydi' if not self.is_showed else '✅ Ko\'rinadi',
        }
        if with_news:
            data['news'] = [new.response(via_ctg=False) for new in self.news_category.all()]
        return data

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.cat_name)
        super().save(*args, **kwargs)

    def get_show(self):
        return 'Showed in site' if self.is_showed else 'Not showed in site'


class New(models.Model):
    title = models.CharField(max_length=100, verbose_name="New's title")
    description = models.TextField(verbose_name='Whole text')
    short_description = models.CharField(max_length=225, null=True, blank=True, verbose_name='Short-Description')
    image = models.ImageField(upload_to='news/', null=True, blank=True)
    hashtag = models.CharField(max_length=255, null=True, blank=True, unique=True)
    views = models.PositiveBigIntegerField(default=0, editable=False)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Creation Date")
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='news_category',
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = 'New'
        verbose_name_plural = 'News'

    def __str__(self):
        return self.title

    def response(self, via_ctg=True):
        data = {
            'id': self.id,
            'title': self.title,
            'short_description': self.short_description,
            'description': self.description,
            'image': "" if not self.image else self.image.url,
            'views': self.views,
            'created_at': self.created_at.strftime("%H:%M | %d.%m.%Y") if self.created_at else None,
        }
        if via_ctg:
            data['category'] = (
                {
                    'id': self.category.id,
                    'name': self.category.cat_name,
                    'slug': self.category.slug,
                }
                if self.category
                else None
            )
        return data

    def orig_desc(self):
        return self.description.split('\n')

    def orig_short_desc(self):
        return self.short_description.split('\n') if self.short_description else []

    def get_tags(self):
        if not self.hashtag:
            return []
        return [tag.strip() for tag in self.hashtag.split('#') if tag.strip()]

    def get_created(self):
        if not self.created_at:
            return ''
        now = timezone.now()
        seconds = (now - self.created_at).total_seconds()
        if seconds < 5:
            return 'Created now'
        if seconds < 60:
            return f"{int(seconds)} soniya oldin yaratildi"
        if seconds < 24 * 3600:
            return self.created_at.strftime('%H:%M')
        return self.created_at.strftime("%H:%M | %d.%m.%Y")

    def get_image(self):
        if self.image:
            return self.image.url
        return None

    def save(self, *args, **kwargs):
        if self.hashtag:
            if "#" not in self.hashtag:
                parts = [f"#{word.lstrip('#')}" for word in self.hashtag.split() if word.lstrip('#')]
                self.hashtag = ' '.join(parts) if parts else None
        else:
            self.hashtag = None
        super().save(*args, **kwargs)


class Comment(models.Model):
    text = models.CharField(max_length=255)
    user = models.CharField(max_length=50, verbose_name="User's name")
    created_at = models.DateTimeField(null=True, blank=True, auto_now_add=True)
    new = models.ForeignKey(New, on_delete=models.CASCADE, related_name='new')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='subcomment')
    is_subcomment = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'

    def get_created(self):
        return self.created_at.strftime('%H:%M | %d:%m:%Y') if self.created_at else ''

    def __str__(self):
        return f"{self.user} | {self.text}"

    def save(self, *args, **kwargs):
        self.is_subcomment = bool(self.parent)
        super().save(*args, **kwargs)


class NewImage(models.Model):
    new = models.ForeignKey(New, on_delete=models.CASCADE, related_name='images')
    img = models.ImageField(upload_to='news/')

    def __str__(self):
        return f"{self.new.title} — image #{self.pk}"


class Contact(models.Model):
    user = models.CharField(max_length=40)
    phone = models.CharField(max_length=55, verbose_name='Phone numb')
    theme = models.CharField(choices=THEME_CONTACT_CHOICES(), max_length=55, default="send_new")
    message = models.TextField()
    is_contacted = models.BooleanField(default=False)
    is_trash = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Contact info"
        verbose_name_plural = "Contact infos"

    def __str__(self):
        return f"{self.user} | {self.message}"


class Subscribe(models.Model):
    email = models.CharField(max_length=40, unique=True, verbose_name='Email')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created date")

    class Meta:
        verbose_name = "Subscription"
        verbose_name_plural = "Subscriptions"

    def __str__(self):
        return self.email
