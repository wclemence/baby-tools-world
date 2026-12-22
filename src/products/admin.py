from django.contrib import admin
from django.core.checks import Tags
from .models import Tag

from .models import Category, Comment, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ('name',)
    list_filter = ("name", "created_at")



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    filter_horizontal = ('tags',)
    list_display = ("name", "category", "price", "average_rating", "rating_count", "created_at","tags" )
    list_select_related = ("category",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("product", "user", "guest_name", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("guest_name", "guest_email", "text", "user__username")
