# -*- coding: utf-8 -*-
"""
Django 项目 Blog 的全局配置文件。
本项目为个人博客：公开首页 + 登录作者发文/编辑，使用内置 SQLite 数据库。
"""
from pathlib import Path

# 项目根目录（manage.py 所在目录）
BASE_DIR = Path(__file__).resolve().parent.parent

# 【开发阶段用，生产环境必须替换为随机字符串并保密】
SECRET_KEY = "django-insecure-替换为你自己的随机密钥-仅用于课程作业本地开发"

# 调试模式：作业本地演示时开启；正式部署前必须改为 False
DEBUG = True

# 允许访问的主机名；本地开发用 * 即可
ALLOWED_HOSTS = ["*"]

# 已安装的应用：内置应用 + 本项目的 blogs 应用
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "blogs",  # 本项目博客应用
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "Blog.urls"

# 模板（HTML 页面）查找路径配置
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "Blog.wsgi.application"

# 数据库：课程作业默认使用 SQLite，无需额外安装数据库服务
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# 内置密码强度校验（保持默认即可）
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# 国际化与时区
LANGUAGE_CODE = "zh-hans"   # 后台与界面使用中文
TIME_ZONE = "Asia/Shanghai"  # 东八区
USE_I18N = True
USE_TZ = True

# 静态文件（CSS/JS/图片）目录
STATIC_URL = "static/"

# 默认主键字段类型（Django 5.x 默认值）
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ----------------------------
# 登录 / 跳转相关配置
# ----------------------------
# 未登录访问需要登录的页面时，跳转到登录页（命名路由 login）
LOGIN_URL = "login"
# 登录成功后默认回到博客首页
LOGIN_REDIRECT_URL = "blogs:index"
# 退出登录后回到首页
LOGOUT_REDIRECT_URL = "blogs:index"
