# -*- coding: utf-8 -*-
"""
博文表单。
新增文章和编辑文章复用同一个 ModelForm：
    - 新增时不传已有记录，表单初始为空；
    - 编辑时传入已有 BlogPost 实例，表单先回填原标题和正文。
"""
from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    class Meta:
        # 绑定的数据模型
        model = BlogPost
        # 表单中允许填写的字段（作者、发布时间由系统/视图自动处理）
        fields = ["title", "text"]
        # 表单字段在页面上显示的中文标签
        labels = {
            "title": "标题",
            "text": "正文",
        }
        # 正文输入框放大一些，便于撰写长文
        widgets = {
            "text": forms.Textarea(attrs={"rows": 10}),
        }
