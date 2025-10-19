from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# superUser
# pranav
# Joshi@123


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    fieldsets = UserAdmin.fieldsets + (
        ("Profile Info", {"fields": ("bio", "location", "profile_pic", "github_link")}),
    )


admin.site.register(CustomUser, CustomUserAdmin)
