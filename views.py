# -*- coding: utf-8 -*-
"""
博客视图（请求处理逻辑）。
权限规则对应作业要求：
    1. 访客（未登录）可以浏览首页、阅读全部公开博文；
    2. 新增、编辑文章必须先登录（@login_required）；
    3. 编辑时在处理表单之前核对当前登录用户是否为该文章作者，
       非作者一律拒绝修改。
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import BlogPost
from .forms import BlogPostForm


def index(request):
    """首页（公开）：展示作者自我介绍，并按日期倒序列出全部博文。"""
    # select_related 一次性带出作者信息，避免重复查询数据库
    posts = BlogPost.objects.select_related("owner").all()
    # 首页自我介绍内容（可按个人情况在模板或此处修改）
    intro = {
        "name": "powepiqy",
        "bio": "这里记录我的学习笔记、校园观察与作品分享，主要关注 Web 开发与人工智能方向。",
    }
    return render(request, "blogs/index.html", {"posts": posts, "intro": intro})


@login_required
def new_post(request):
    """新增博文：表单合法保存后，把作者记为当前登录用户。"""
    if request.method == "POST":
        # 用提交的数据构造表单
        form = BlogPostForm(request.POST)
        if form.is_valid():
            # 先暂存，不立即入库，以便补充作者字段
            post = form.save(commit=False)
            post.owner = request.user  # 作者 = 当前登录用户
            post.save()
            messages.success(request, "文章已发布。")
            return redirect("blogs:index")
    else:
        # 首次进入：空白表单
        form = BlogPostForm()
    return render(request, "blogs/new_post.html", {"form": form})


@login_required
def edit_post(request, post_id):
    """
    编辑博文：先回填原标题和正文；
    保存前校验当前用户是否为作者，非作者拒绝修改。
    """
    post = get_object_or_404(BlogPost, id=post_id)

    # 权限校验：只有文章本人才能编辑，否则提示并返回首页
    if post.owner != request.user:
        messages.error(request, "抱歉，你只能编辑自己发布的文章。")
        return redirect("blogs:index")

    if request.method == "POST":
        # 用提交数据覆盖已有记录实例
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()  # 保存后仍是原来那一条记录，文章数量不变
            messages.success(request, "修改已保存。")
            return redirect("blogs:index")
    else:
        # 首次进入：回填原有内容
        form = BlogPostForm(instance=post)
    return render(request, "blogs/edit_post.html", {"form": form, "post": post})
