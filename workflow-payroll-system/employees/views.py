from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import models

from .models import Employee, Task
from payroll.models import Attendance

# LOGIN
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/dashboard/')

        else:
            return render(request, 'login.html', {
                'error': 'Invalid Username or Password'
            })

    return render(request, 'login.html')


# LOGOUT
def logout_view(request):

    logout(request)

    return redirect('/login/')


# DASHBOARD
@login_required
def dashboard(request):

    return render(request, 'dashboard.html')


# EMPLOYEE LIST
@login_required
def employees(request):

    employee_list = Employee.objects.all()

    return render(request, 'employees.html', {
        'employees': employee_list
    })


# ADD EMPLOYEE
@login_required
def add_employee(request):

    if request.method == "POST":

        Employee.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            department=request.POST.get('department'),
            salary=request.POST.get('salary'),
            address=request.POST.get('address'),
            phone=request.POST.get('phone'),
            joining_date=request.POST.get('joining_date')
        )

        return redirect('/employees/')

    return render(request, 'add_employee.html')


# EDIT EMPLOYEE
@login_required
def edit_employee(request, id):

    employee = get_object_or_404(Employee, id=id)

    if request.method == "POST":

        employee.name = request.POST.get('name')
        employee.email = request.POST.get('email')
        employee.department = request.POST.get('department')
        employee.salary = request.POST.get('salary')
        employee.address = request.POST.get('address')
        employee.phone = request.POST.get('phone')
        employee.joining_date = request.POST.get('joining_date')

        employee.save()

        return redirect('/employees/')

    return render(request, 'edit_employee.html', {
        'employee': employee
    })


# DELETE EMPLOYEE
@login_required
def delete_employee(request, id):

    employee = get_object_or_404(Employee, id=id)

    employee.delete()

    return redirect('/employees/')


# ATTENDANCE
@login_required
def attendance(request):


    if request.method == "POST":

        employee_id = request.POST.get("employee")
        status = request.POST.get("status")
        today = request.POST.get("date")

        employee = Employee.objects.get(id=int(employee_id))

        Attendance.objects.create(
            employee=employee,
            date=today,
            status=status
        )

        return redirect('/attendance/')

    employees = Employee.objects.all()
    attendance_data = Attendance.objects.all()

    total_employees = Employee.objects.count()
    present_count = Attendance.objects.filter(status="Present").count()
    absent_count = Attendance.objects.filter(status="Absent").count()
    late_count = Attendance.objects.filter(status="Late").count()

    context = {
        'employees': employees,
        'attendance_data': attendance_data,
        'total_employees': total_employees,
        'present_count': present_count,
        'absent_count': absent_count,
        'late_count': late_count,
    }

    return render(request, 'attendance.html', context)


# TASKS
@login_required
def tasks(request):

    from .models import Task

    if request.method == "POST":

        employee_id = request.POST.get("employee")
        task_title = request.POST.get("title")
        status = request.POST.get("status")

        employee = Employee.objects.get(id=employee_id)

        Task.objects.create(
            employee=employee,
            title=task_title,
            status=status
        )

        return redirect('/tasks/')

    employees = Employee.objects.all()
    tasks = Task.objects.all()

    context = {
        'employees': employees,
        'tasks': tasks
    }

    return render(request, 'tasks.html', context)


# REPORTS
@login_required
def reports(request):

    from payroll.models import Attendance
    from .models import Employee, Task

    total_employees = Employee.objects.all().distinct().count()

    total_salary = 0

    employees = Employee.objects.all()

    for employee in employees:
        total_salary += employee.salary

    present_count = Attendance.objects.filter(
        status="Present"
    ).values('employee').distinct().count()

    absent_count = Attendance.objects.filter(
        status="Absent"
    ).values('employee').distinct().count()

    total_tasks = Task.objects.count()

    context = {
        'total_employees': total_employees,
        'total_salary': total_salary,
        'present_count': present_count,
        'absent_count': absent_count,
        'total_tasks': total_tasks,
    }

    return render(request, 'reports.html', context)