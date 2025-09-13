from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=200, verbose_name="ФИО")
    position = models.CharField(max_length=100, verbose_name="Должность")
    department = models.CharField(verbose_name="Отдел")
    hire_date = models.DateField(verbose_name="Дата приема на работу")
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Зарплата")

    def __str__(self):
        return self.full_name