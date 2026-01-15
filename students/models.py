from django.core.exceptions import ValidationError
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    university_id = models.IntegerField(unique=True)
    national_id = models.IntegerField()
    mobile = models.CharField(max_length=10)
    address = models.CharField(max_length=150)
    date_of_birth = models.DateField()
    image = models.ImageField(upload_to='students/')

    def clean(self):
        # التحقق من الاسم
        if not self.name.replace(" ", "").isalpha():
            raise ValidationError({'name': "الاسم يجب أن يحتوي على حروف فقط"})

        # الرقم الجامعي
        uid = str(self.university_id)
        if len(uid) != 9 or uid[0] not in ['1', '2']:
            raise ValidationError({'university_id': "الرقم الجامعي يجب أن يبدأ بـ 1 أو 2 ويتكون من 9 أرقام"})

        # رقم الهوية
        nid = str(self.national_id)
        if len(nid) != 9 or nid[0] not in ['9', '8', '4']:
            raise ValidationError({'national_id': "رقم الهوية غير صحيح"})

        # رقم الجوال
        if len(self.mobile) != 10 or not (self.mobile.startswith('059') or self.mobile.startswith('056')):
            raise ValidationError({'mobile': "رقم الجوال يجب أن يبدأ بـ 059 أو 056"})

    def save(self, *args, **kwargs):
        self.full_clean()  # هذا يطبق الـ validation قبل الحفظ
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
