from django.db import models

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        abstract = True

class Task(BaseModel):
    summary = models.CharField(max_length=50,
                               verbose_name='Заголовок')
    description = models.TextField(max_length=100,
                                   null=True,
                                   blank=True,
                                   verbose_name='Описание')
    types = models.ManyToManyField('webapp.Type',
                                   verbose_name='Типы',
                                   related_name='tasks',
                                   blank=True,
                                   through='webapp.TaskType',
                                   through_fields=('task', 'type'))

    def __str__(self):
        return f'{self.id} - {self.summary}'


class Status(BaseModel):
    task = models.ForeignKey('webapp.Task', related_name='statuses', on_delete=models.CASCADE,
                             verbose_name='Задача')
    name = models.CharField(max_length=50, verbose_name='Название статуса')

    def __str__(self):
        return self.name


class Type(BaseModel):
    name = models.CharField(max_length=50, verbose_name='Название типа')

    def __str__(self):
        return self.name


class TaskType(BaseModel):
    task = models.ForeignKey('webapp.Task', related_name='task_types',
                             on_delete=models.CASCADE,
                             verbose_name='Задача')
    type = models.ForeignKey('webapp.Type', related_name='type_tasks',
                             on_delete=models.CASCADE,
                             verbose_name='Тип')



