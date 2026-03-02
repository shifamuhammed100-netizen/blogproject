from django.contrib import admin
from django.template.defaulttags import comment

# Register your models here.

from .models import Post, Comment

admin.site.register(Post)
admin.site.register(Comment)