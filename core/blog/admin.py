from django.contrib import admin

from .models import Post,Category
from django.contrib.auth.admin import UserAdmin
# ------------------------------------------------------------------
# class PostAdmin(UserAdmin):
#     list_display = ("author", "title", "status","category")

admin.site.register(Post)
admin.site.register(Category)