from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# แสดงข้อมูลทั้งหมด
def index(request):
    students = Student.objects.all()
    return render(request, 'index.html', {'students': students})


# เพิ่มข้อมูล (Form.html)
def create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm()

    return render(request, 'form.html', {'form': form})


# แก้ไขข้อมูล
def update(request, id):
    student = get_object_or_404(Student, pk=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm(instance=student)

    return render(request, 'form.html', {'form': form})


# ลบข้อมูล
def delete(request, id):
    student = get_object_or_404(Student, pk=id)
    student.delete()
    return redirect('index')