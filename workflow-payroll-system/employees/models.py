from django.db import models


class Employee(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    department = models.CharField(max_length=100)

    salary = models.IntegerField()

    address = models.CharField(
        max_length=200,
        null=True,
        blank=True
    )

    phone = models.CharField(
        max_length=20,
        null=True,
        blank=True
    )

    joining_date = models.DateField(
        null=True,
        blank=True
    )

    photo = models.ImageField(
        upload_to='employee_photos/',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name


    status = models.CharField(max_length=20)

    date = models.DateField(auto_now_add=True)


class Task(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    status = models.CharField(max_length=50)