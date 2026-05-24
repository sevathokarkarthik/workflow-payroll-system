from django.contrib import admin
from django.urls import path

from employees.views import (
    login_view,
    logout_view,
    dashboard,
    employees,
    add_employee,
    edit_employee,
    delete_employee,
    attendance,
    tasks,
    reports
)

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', login_view),

    path('login/', login_view),

    path('logout/', logout_view),

    path('dashboard/', dashboard),

    path('employees/', employees),

    path('add-employee/', add_employee),

    path('edit-employee/<int:id>/', edit_employee),

    path('delete-employee/<int:id>/', delete_employee),

    path('attendance/', attendance),

    path('tasks/', tasks),

    path('reports/', reports),

]