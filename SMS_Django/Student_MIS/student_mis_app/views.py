from django.shortcuts import render
from .models import Student

# Create your views here.
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students':students})

def report(request):
    students = Student.objects.all()
    
    report_data = []
    for student in students:
        total = student.phy + student.chem + student.math
        average = total / 3
        
        # Simple grading logic
        if average >= 90:
            grade = 'A+'
        elif average >= 75:
            grade = 'A'
        elif average >= 60:
            grade = 'B'
        elif average >= 50:
            grade = 'C'
        else:
            grade = 'F'
        
        report_data.append({
            'regno': student.regno,
            'name': student.student_name,
            'branch': student.branch,
            'phy': student.phy,
            'chem': student.chem,
            'math': student.math,
            'total': total,
            'average': round(average, 2),
            'grade': grade
        })
    return render(request, 'report.html', {'report_data': report_data})

def toppers(request):
    students = Student.objects.all()

    # Overall topper (based on total marks)
    overall_topper = None
    highest_total = -1
    for student in students:
        total = student.phy + student.chem + student.math
        if total > highest_total:
            highest_total = total
            overall_topper = student

    # Subject-wise toppers
    phy_topper = max(students, key=lambda s: s.phy, default=None)
    chem_topper = max(students, key=lambda s: s.chem, default=None)
    math_topper = max(students, key=lambda s: s.math, default=None)

    context = {
        'overall_topper': overall_topper,
        'overall_total': highest_total,
        'phy_topper': phy_topper,
        'chem_topper': chem_topper,
        'math_topper': math_topper,
    }
    return render(request, 'toppers.html', context)


def search(request):
    query = request.GET.get('q', '')
    if query:
        students = Student.objects.filter(student_name__icontains=query)
    else:
        students = []
    return render(request, 'search.html', {'students':students})