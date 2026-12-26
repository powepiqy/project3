# -*- coding: utf-8 -*-
"""ASGI 部署入口（课程作业本地运行一般不需要直接使用）。"""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Blog.settings")

application = get_asgi_application()
