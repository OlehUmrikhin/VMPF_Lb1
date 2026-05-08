from django.db import models

# Create your models here.
class Student(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="ПІБ")
    group = models.CharField(max_length=20, verbose_name="Група")
    programming_grade = models.IntegerField(verbose_name="Програмування", blank=True, null=True)
    probability_grade = models.IntegerField(verbose_name="Теорія ймовірностей", blank=True, null=True)
    philosophy_grade = models.IntegerField(verbose_name="Філософія", blank=True, null=True)
    phone = models.CharField(max_length=15, verbose_name="Телефон", blank=True, null=True)
    email = models.EmailField(verbose_name="Електронна пошта", blank=True, null=True)
    photo = models.ImageField(upload_to='students_photos/', verbose_name="Фото", blank=True, null=True)

    def __str__(self):
        return f"{self.full_name} ({self.group})"