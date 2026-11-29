from django.contrib import admin
from . models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# Register your models here.
class UserAdmin(BaseUserAdmin):
    # custom user
    ordering = ['email']
    list_display = ['email','nama','is_staff']

    # custom untuk form change
    fieldsets = (
        (None, {'fields': ['email', 'nama', 'password']}),
        ('Personal Info', {'fields': ['tmpt_lahir', 'tgl_lahir', 'no_telp']}),
        ('Permission', {'fields': ['groups', 'is_active', 'is_staff', 'is_superuser']}),
    )

    # custom untuk form add
    add_fieldsets = [
        (None, {
            'classes': ['wide'], 
            'fields': ['nama', 'email', 'password1', 'password2'],
        }),
    ]

admin.site.register(User, UserAdmin)