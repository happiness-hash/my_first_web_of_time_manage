# tracker/forms.py

from django import forms
from .models import TimeEntry


class TimeEntryForm(forms.ModelForm):
    """用于创建和编辑 TimeEntry 模型的表单"""

    # ModelForm 允许我们直接从模型创建表单字段
    class Meta:
        model = TimeEntry
        # 定义用户在前端需要填写的字段
        fields = ['project_name', 'description', 'start_time', 'end_time']

        # 可选：自定义输入控件，使时间/日期输入更友好
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    # 可选：在表单初始化时设置默认值或进行额外处理
    def __init__(self, *args, **kwargs):
        # 移除 'user' 字段，因为我们会从请求中自动获取
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        # 美化表单：为所有字段添加 CSS class
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
# tracker/forms.py (添加到文件末尾)
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    """
    用于用户注册的表单，继承自 Django 内置的 UserCreationForm。
    """
    class Meta(UserCreationForm.Meta):
        # 允许用户填写所有默认字段
        fields = UserCreationForm.Meta.fields