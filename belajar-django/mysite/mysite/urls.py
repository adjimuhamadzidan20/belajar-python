from django.contrib import admin
from django.urls import path, include

# from . views import index, blog, contact
from . views import index, contact

urlpatterns = [
    path('', index),
    path('blog/', include('blog.urls')),
    path('contact/', contact),
    path('admin/', admin.site.urls),
]
