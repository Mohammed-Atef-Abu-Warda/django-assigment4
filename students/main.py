from django.contrib import admin
from .models import Student

# تسجيل الموديل في لوحة الإدارة
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'university_id', 'national_id', 'mobile', 'address', 'date_of_birth')
    search_fields = ('name', 'university_id', 'national_id', 'mobile')
