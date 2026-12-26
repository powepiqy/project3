# -*- coding: utf-8 -*-
"""blogs 应用配置。"""
from django.apps import AppConfig


class BlogsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "blogs"
    verbose_name = "个人博客"
