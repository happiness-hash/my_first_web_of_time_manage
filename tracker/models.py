# tracker/models.py
from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta


class TimeEntry(models.Model):
    """用于存储单个时间追踪记录的条目。"""

    # 关联到 Django 内置的用户模型。CASCADE 表示用户删除时，其所有记录也删除
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    project_name = models.CharField(max_length=100, verbose_name="项目名称")

    description = models.TextField(verbose_name="工作内容描述")

    start_time = models.DateTimeField(verbose_name="开始时间")
    # end_time 允许为空（用户可能正在计时）
    end_time = models.DateTimeField(null=True, blank=True, verbose_name="结束时间")

    # 自动计算时长，使用 @property 使其像属性一样调用
    @property
    def duration(self):
        if self.start_time and self.end_time:
            return self.end_time - self.start_time
        return timedelta(0)  # 如果没有结束时间，返回零时长

    class Meta:
        ordering = ['-start_time']  # 默认按开始时间倒序排列

    def __str__(self):
        # 格式化输出，方便在管理后台查看
        return f"{self.user.username} - {self.project_name} ({self.start_time.strftime('%Y-%m-%d')})"