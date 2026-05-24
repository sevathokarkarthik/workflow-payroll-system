from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Employee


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

    return render(request, 'attendance.html')


# TASKS
@login_required
def tasks(request):

    return render(request, 'tasks.html')


# REPORTS
@login_required
def reports(request):

    return render(request, 'reports.html')