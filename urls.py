# -*- coding: utf-8 -*-
"""blogs 应用路由：把 URL 映射到对应视图。"""
from django.urls import path

from . import views

# 应用命名空间，便于反向解析，如 blogs:index
app_name = "blogs"

urlpatterns = [
    path("", views.index, name="index"),            # 首页 / 博文列表（公开）
    path("new/", views.new_post, name="new_post"),  # 发布新文章（需登录）
    path("edit/<int:post_id>/", views.edit_post, name="edit_post"),  # 编辑文章（作者本人）
]
