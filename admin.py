# -*- coding: utf-8 -*-
"""把 BlogPost 模型注册到 Django 管理后台，便于用超级用户录入和管理博文。"""
from django.contrib import admin

from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    # 后台列表页展示的字段
    list_display = ("title", "owner", "date_added")
    # 支持按作者、发布时间筛选
    list_filter = ("owner", "date_added")
    # 按标题搜索
    search_fields = ("title", "text")
