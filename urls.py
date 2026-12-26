# -*- coding: utf-8 -*-
"""项目根路由配置：把 blogs 应用的路由挂载到根路径，并接入内置登录/退出路由。"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),                 # 管理后台
    path("accounts/", include("django.contrib.auth.urls")),  # 内置登录/退出
    path("", include("blogs.urls")),                 # 博客应用页面
]
