from django.db import models
from django.utils.text import slugify 

class Tujuan (models.Model):
    namaPenumpang = models.CharField(max_length=50)
    namaPengemudi = models.CharField(max_length=50)
    tujuan = models.TextField()
    profil = models.ImageField(blank=True, default='profil,png')
    slug = models.SlugField(blank=True, editable=False)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.namaPenumpang)
        super(Tujuan, self).save(*args, **kwargs)

    def __str__(self):
        return "{} {}".format(self.id, self.namaPenumpang)
