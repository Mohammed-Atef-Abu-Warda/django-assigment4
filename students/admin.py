from django.contrib import admin

# Register your models here.
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'university_id', 'national_id', 'mobile', 'address', 'date_of_birth')
