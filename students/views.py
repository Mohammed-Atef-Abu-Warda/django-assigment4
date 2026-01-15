from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

# صفحة إضافة طالب جديد
def add_student(request):
    form = StudentForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()  # حفظ البيانات في قاعدة البيانات
        return redirect('student_list')  # بعد الحفظ، نذهب لصفحة عرض الطلاب
    return render(request, 'add_student.html', {'form': form})

# صفحة عرض جميع الطلاب
def student_list(request):
    students = Student.objects.all()  # جلب كل الطلاب
    return render(request, 'student_list.html', {'students': students})
