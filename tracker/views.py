# tracker/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import TimeEntry


@login_required  # 确保只有登录用户才能访问此视图
def time_entry_list(request):
    """主页：显示当前用户的工时记录列表"""

    # 1. 从数据库获取当前用户的所有时间记录
    #    我们使用 select_related('user') 来避免额外的数据库查询
    entries = TimeEntry.objects.filter(user=request.user).select_related('user')

    context = {
        'entries': entries,
        'has_entries': entries.exists(),  # 检查是否有记录，方便模板显示
    }

    return render(request, 'tracker/time_entry_list.html', context)


# tracker/views.py (添加以下代码到文件末尾)

from .forms import TimeEntryForm  # 导入刚刚创建的表单


@login_required
def time_entry_create(request):
    """处理用户新增时间记录的视图"""

    if request.method == 'POST':
        # 1. POST请求：绑定数据到表单
        form = TimeEntryForm(request.POST)

        if form.is_valid():
            # 2. 数据有效：保存记录
            entry = form.save(commit=False)

            # 3. 关联当前登录用户
            entry.user = request.user
            entry.save()

            # 4. 重定向到主页 (记录列表)
            return redirect('tracker:home')

    else:
        # GET请求：显示空表单
        form = TimeEntryForm()

    context = {
        'form': form,
        'page_title': '新增时间记录',
    }

    return render(request, 'tracker/time_entry_form.html', context)


# tracker/views.py (添加 import 和新的视图函数)

from django.shortcuts import render, redirect
# 确保已导入 login 函数，用于注册成功后自动登录
from django.contrib.auth import login
from django.urls import reverse
# 导入我们刚刚创建的注册表单
from .forms import RegisterForm


# ... (其他导入保持不变)
# ... (time_entry_list 和 time_entry_create 视图保持不变)

def register(request):
    """
    处理用户注册页面的显示和表单提交。
    """
    if request.user.is_authenticated:
        # 如果用户已登录，则重定向到主页
        return redirect('tracker:home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            # 保存用户，并使用 Django 的 login 函数实现自动登录
            user = form.save()
            login(request, user)

            # 注册成功后重定向到主页，使用 reverse 确保 URL 正确
            return redirect(reverse('tracker:home'))
    else:
        form = RegisterForm()

    # 渲染注册模板
    return render(request, 'registration/register.html', {'form': form, 'page_title': '用户注册'})