from django import forms
from .models import Student

# نموذج الطالب لواجهة الإدخال
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"

    # التحقق من الاسم: أحرف فقط
    def clean_name(self):
        name = self.cleaned_data['name']
        if not name.replace(" ", "").isalpha():
            raise forms.ValidationError("الاسم يجب أن يحتوي على حروف فقط")
        return name

    # التحقق من الرقم الجامعي: 9 أرقام ويبدأ بـ 1 أو 2
    def clean_university_id(self):
        uid = str(self.cleaned_data['university_id'])
        if len(uid) != 9 or uid[0] not in ['1', '2']:
            raise forms.ValidationError("الرقم الجامعي يجب أن يبدأ بـ 1 أو 2 ويتكون من 9 أرقام")
        return self.cleaned_data['university_id']

    # التحقق من رقم الهوية: 9 أرقام ويبدأ بـ 9 أو 8 أو 4
    def clean_national_id(self):
        nid = str(self.cleaned_data['national_id'])
        if len(nid) != 9 or nid[0] not in ['9', '8', '4']:
            raise forms.ValidationError("رقم الهوية غير صحيح")
        return self.cleaned_data['national_id']

    # التحقق من رقم الجوال: يبدأ بـ 059 أو 056 وطوله 10 أرقام
    def clean_mobile(self):
        mobile = self.cleaned_data['mobile']
        if len(mobile) != 10 or not (mobile.startswith('059') or mobile.startswith('056')):
            raise forms.ValidationError("رقم الجوال يجب أن يبدأ بـ 059 أو 056")
        return mobile

    # التحقق من نوع الصورة
    def clean_image(self):
        image = self.cleaned_data['image']
        if not image.name.lower().endswith(('.jpg', '.png')):
            raise forms.ValidationError("الصورة يجب أن تكون jpg أو png")
        return image
