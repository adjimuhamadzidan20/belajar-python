from django.db import models

# Create your models here.
class Kontak(models.Model):
    nama = models.CharField(max_length=30)
    email = models.EmailField()
    pesan = models.TextField()

    def __str__(self):
        return "%d %s" % (self.id, self.nama)