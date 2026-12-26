# 个人博客（Django）— 项目三 Web 开发作业

一个用 Django 实现的个人博客网站：首页公开展示作者自我介绍并按日期倒序列出全部博文；登录作者可以发布新文章、编辑自己的文章；非作者无权修改他人文章。

## 一、技术栈

- 后端：Python 3.10+ / Django 5.1
- 数据库：内置 SQLite（课程作业无需额外安装数据库服务）
- 前端：Django 模板 + 原生 HTML/CSS
- 登录认证：Django 内置 `django.contrib.auth`

## 二、本地运行步骤

> 以下命令均在本项目根目录（`manage.py` 所在目录）下执行。

### 1. 准备环境并安装依赖

```bash
# （可选）创建并激活虚拟环境
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. 创建超级用户（管理员）

```bash
python manage.py createsuperuser
```

按提示输入用户名、邮箱、密码，用于登录管理后台 `http://127.0.0.1:8000/admin/`。

### 4. 启动开发服务器

```bash
python manage.py runserver
```

浏览器访问 `http://127.0.0.1:8000/` 即可看到博客首页。

## 三、准备演示数据

1. **录入两篇短文**：用超级用户登录后台 `/admin/`，在「博文」中新增两篇短文（标题 + 正文），用于检查首页的日期排序与列表展示。
2. **准备两个普通账号**：在后台「用户」中新增两个普通账号，用于演示“作者可编辑自己的文章、他人不可编辑”。
3. 也可以在登录后通过首页右上角「写新文章」发布博文，新文章的作者会自动记为当前登录用户。

## 四、访问权限规则（已逐条验证）

| 角色 | 操作 | 预期结果 |
| --- | --- | --- |
| 访客（未登录） | 打开首页、阅读文章 | 全部博文公开可读 |
| 访客（未登录） | 尝试新增 / 编辑文章 | 跳转登录页，要求先登录 |
| 已登录作者 | 发布文章、修改自己文章的标题 | 同一篇文章标题更新，文章总数不变 |
| 另一已登录用户 | 尝试编辑作者的文章 | 修改被拒绝，文章保持原作者版本 |

> 权限校验位置：`blogs/views.py` 的 `edit_post` 视图在处理编辑表单之前，先比较 `post.owner` 与当前登录用户 `request.user`；新增、编辑视图均使用 `@login_required` 装饰器要求登录。

## 五、目录结构

```
blog_project/
├── manage.py                  # Django 命令行入口
├── requirements.txt           # 依赖清单
├── README.md                  # 本说明（本地运行步骤）
├── Blog/                      # Django 项目配置包
│   ├── settings.py            # 全局配置
│   ├── urls.py                # 根路由
│   ├── wsgi.py / asgi.py      # 部署入口
└── blogs/                     # 博客应用
    ├── models.py              # BlogPost 数据模型（title/text/date_added/owner）
    ├── forms.py               # 博文表单（新增 / 编辑复用）
    ├── views.py               # 视图与权限校验
    ├── urls.py                # 应用路由
    ├── admin.py               # 后台注册
    ├── migrations/            # 数据库迁移文件
    └── templates/
        ├── blogs/             # 首页、新增、编辑等页面
        └── registration/      # 登录页
```

## 六、提交说明

按作业要求需提交：

1. **GitHub 仓库链接**：包含 Django 源码、依赖清单（`requirements.txt`）和本 README（含本地运行说明）。私有仓库需授权教师 / 助教访问。
2. **实验报告 PDF**：说明页面流程与个人贡献，并附上可运行网站的证据截图（公开首页、作者保存后的修改、另一账号尝试编辑被拒绝的结果）。
