from django.contrib import admin
from .models import *

# register bagian artikel & kategori ke admin
admin.site.register(Artikel)
admin.site.register(Kategori)
