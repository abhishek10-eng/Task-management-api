from django.db import models

class TitleChooices(models.TextChoices):

    backend = 'backend','backend'
    frontend = 'frontend','frontend'

class StatusChooices(models.TextChoices):

    Done = 'done','done'
    Not_completed = 'not_completed','not_completed'

class RoleChoices(models.TextChoices):

    admin = 'admin','admin'
    user = 'user','user'

class User(models.Model):

    role = models.CharField(max_length=100,choices=RoleChoices.choices)

class Task(models.Model):

    Title = models.CharField(max_length=100,choices=TitleChooices.choices),
    Descripition = models.TextField(),
    Due_date = models.DateField(),
    status = models.CharField(max_length=100,choices=StatusChooices.choices),
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    
