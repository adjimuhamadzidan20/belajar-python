from django.db import models
from django.utils.text import slugify

# models kategori
class Kategori(models.Model):
    nama = models.CharField(max_length=255)
    slugKat = models.SlugField(editable=False, blank=True)

    def save(self, *args, **kwargs):
        self.slugKat = slugify(self.nama)
        return super(Kategori, self).save(*args, **kwargs)

    def __str__(self):
        return "{}. {}".format(self.id, self.nama)

# models artikel
class Artikel(models.Model):
    judul = models.CharField(max_length=255)
    isi = models.TextField(null=True, blank=True)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE)
    slugArt = models.SlugField(editable=False, blank=True)
    public = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.slugArt = slugify(self.judul)
        return super(Artikel, self).save(*args, **kwargs)
    
    def __str__(self):
        return "{}. {}".format(self.id, self.judul)