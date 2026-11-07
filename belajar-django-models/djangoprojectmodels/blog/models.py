from django.db import models

# Create your models here.
class Article(models.Model):
    title = models.CharField(max_length=250)
    fill = models.TextField(null=True)

    OPTION_CATEGORY = [
        ('python','python'),
        ('django','django'),
        ('javascript','javascript'),
    ]

    categori = models.CharField(max_length=50, choices=OPTION_CATEGORY)