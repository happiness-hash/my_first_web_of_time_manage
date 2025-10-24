# tracker/urls.py

from django.urls import path
from . import views

app_name = 'tracker'

urlpatterns = [
    # 主页路径：当用户访问根路径 / 时，执行 time_entry_list 视图
    path('', views.time_entry_list, name='home'),
]
# tracker/urls.py

from django.urls import path
from . import views

app_name = 'tracker'

urlpatterns = [
    # 主页/记录列表
    path('', views.time_entry_list, name='home'),

    # 新增记录路径
    path('new/', views.time_entry_create, name='entry_create'),
]