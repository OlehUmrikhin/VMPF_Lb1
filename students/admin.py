from django.contrib import admin
from .models import Student
import csv
from django.urls import path
from django.shortcuts import render, redirect
from django.contrib import messages
# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'group', 'programming_grade', 'probability_grade', 'philosophy_grade', 'phone', 'email')
    
    def get_urls(self):
        urls = super().get_urls()
        my_urls = [
            path('import-csv/', self.import_csv, name='import_csv'),
        ]
        return my_urls + urls

    def import_csv(self, request):
        if request.method == "POST":
            csv_file = request.FILES.get("csv_file")
            
            if not csv_file.name.endswith('.csv'):
                messages.error(request, 'Це не CSV файл. Будь ласка, завантажте правильний формат.')
                return redirect('..')
            
            file_data = csv_file.read().decode('utf-8-sig').splitlines()
            csv_reader = csv.reader(file_data, delimiter=',')
            next(csv_reader) # Пропускаємо перший рядок (заголовки)

            students_added = 0
            for row in csv_reader:
                if len(row) >= 5:
                    Student.objects.create(
                        full_name=row[0].strip(),
                        group=row[1].strip(),
                        programming_grade=int(row[2]) if row[2] else None,
                        probability_grade=int(row[3]) if row[3] else None,
                        philosophy_grade=int(row[4]) if row[4] else None,
                        phone=row[5].strip() if len(row) > 5 and row[5].strip() else None,
                        email=row[6].strip() if len(row) > 6 and row[6].strip() else None,
                    )
                    students_added += 1
            
            messages.success(request, f'Успішно імпортовано {students_added} студентів.')
            return redirect('..')
            
        return render(request, 'admin/csv_form.html')