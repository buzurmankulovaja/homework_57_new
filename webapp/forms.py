from django import forms
from django.forms import widgets

from webapp.models import Type

class TaskForm(forms.Form):
    summary = forms.CharField(max_length=50, min_length=3, required=True, label='Заголовок', widget=widgets.Input(attrs={'class': 'form-control'}))
    description = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control'}), required=True, label='Описание')
    types = forms.ModelMultipleChoiceField(queryset=Type.objects.all(), required=False, label='Типы')