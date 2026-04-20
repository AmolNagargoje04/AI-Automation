from django.contrib import admin
from .models import Student

# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    
    list_display = ('regno', 'student_name', 'branch', 'phy', 'chem', 'math')

admin.site.register(Student, StudentAdmin)