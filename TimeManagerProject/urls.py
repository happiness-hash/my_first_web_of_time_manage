"""
URL configuration for TimeManagerProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

# TimeManagerProject/urls.py

from django.contrib import admin
from django.urls import path, include
# 导入 tracker 应用的 views，以便直接使用 register 视图
from tracker import views as tracker_views

urlpatterns = [
    # Django Admin 界面
    path('admin/', admin.site.urls),

    # 引入 Django 内置的认证系统 URL（包括登录、登出、密码重置等）
    path('accounts/', include('django.contrib.auth.urls')),

    # 引入我们自己的 tracker 应用的 URL
    path('', include('tracker.urls')),
# 注册 URL：我们将其放在 /accounts/register/
    path('accounts/register/', tracker_views.register, name='register'), # <-- 新增
]
# tracker/urls.py

