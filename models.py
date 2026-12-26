# -*- coding: utf-8 -*-
"""
博客数据模型：一篇博文对应数据库中的一条 BlogPost 记录。
字段对应作业要求：
    title       文章标题
    text        文章正文
    date_added  发布时间（自动记录创建时刻）
    owner       文章作者（关联到 Django 内置用户表）
"""
from django.db import models
from django.contrib.auth.models import User


class BlogPost(models.Model):
    # 文章标题，最长 200 字
    title = models.CharField(max_length=200, verbose_name="标题")

    # 文章正文，不限长度的长文本
    text = models.TextField(verbose_name="正文")

    # 发布时间：记录创建时自动填入当前时间，之后不再改动
    date_added = models.DateTimeField(auto_now_add=True, verbose_name="发布时间")

    # 作者：一条博文属于一个用户；用户删除时其博文一并删除
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="blog_posts",
        verbose_name="作者",
    )

    class Meta:
        # 列表默认按发布时间倒序，最新的文章排在最前面
        ordering = ["-date_added"]
        verbose_name = "博文"
        verbose_name_plural = "博文"

    def __str__(self):
        # 在后台/调试中显示标题作为记录标识
        return self.title
