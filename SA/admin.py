from django.contrib import admin
from .models import Category,Comment,Contact,New,NewImage,Subscribe
from django.utils.html import format_html


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'cat_name', 'slug', 'is_showed', 'new_count')
    list_display_links = ('id', 'cat_name')
    search_fields = ['cat_name']
    
    @admin.display(empty_value=0)
    def new_count(self, obj):
        cnt = obj.news_category.all().count()
        html = "<a href='/admin/app1/new/?category__id__exact={}'>{}</a>"
        return format_html(html, obj.id, cnt)
        
    new_count.short_description = 'Yangiliklar soni'


class NewImageAdmin(admin.StackedInline):
    model = NewImage
    extra=1
    
  
class CommentAdmin(admin.StackedInline):
    model = Comment
    extra=1

@admin.register(New)
class NewAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'show_short_des', 'show_des', 'hashtag', 'views', 'show_created_at', 'show_image']
    list_display_links = ['id', 'title', 'category', 'show_short_des']
    list_filter = ['id', 'category', 'views']
    readonly_fields = ['id', 'views', 'created_at']
    inlines = [NewImageAdmin, CommentAdmin]

    fieldsets = [
        ('General', {'fields': ('title', 'short_description', 'description')}),
        ('Extra', {'fields': ('hashtag', 'image', 'category')}),
        ('Read-only', {'fields': ('id', 'views', 'created_at')}),
    ]

    @admin.display(description='Short', ordering='short_description', empty_value='---')
    def show_short_des(self, obj):
        if not obj.short_description: return None
        if len(obj.short_description) <= 40: return obj.short_description
        return format_html('<span title="{}">{}...</span>', obj.short_description, obj.short_description[:40])

    @admin.display(description='Short', ordering='short_description', empty_value='---')
    def show_des(self, obj):
        if not obj.description: return None
        if len(obj.description) <= 40: return obj.description
        return format_html('<span title="{}">{}...</span>', obj.description, obj.description[:40])

    @admin.display(description='Created date', ordering='created_at')
    def show_created_at(self, obj): return obj.get_created()

    @admin.display(description='Image')
    def show_image(self, obj):
        if not obj.image: return '---'
        return format_html('<img src="{}" width="100" height="100" style="object-fit: cover;">', obj.image.url)

        
        
    
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'text', 'new', 'parent', 'is_subcomment')
    list_display_links = ('user', 'text', 'new')
    list_filter = ('user', 'is_subcomment', 'parent')
    
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'message', 'is_contacted', 'is_trash')
    list_display_links = ('user', 'phone', 'message')
    list_filter = ('user', 'is_contacted', 'is_trash')


@admin.register(Subscribe)
class SubscribeAdmin(admin.ModelAdmin):
    list_display = ('email', 'created_at', 'is_active')
    list_display_links = ['email']
    list_filter = ('created_at', 'is_active')
    


# Register your models here.
