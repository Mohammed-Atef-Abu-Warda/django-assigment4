from django.urls import path
from .views import add_student, student_list

urlpatterns = [
    path('', add_student, name='add_student'),  # الصفحة الرئيسية: إضافة طالب
    path('students/', student_list, name='student_list'),  # صفحة عرض الطلاب
]
