from django.shortcuts import render
from .models import Employee
from django.db.models import Q

def employee_list(request):
    search_query = request.GET.get('search', '')

    if search_query:
        employees = Employee.objects.filter(name__icontains=search_query)
    else:
        employees = Employee.objects.all()

    return render(request, 'employ.html', {
        'employees': employees,
        'search_query': search_query
    })


def advanced_search(request):
    # Получаем параметры
    name = request.GET.get('name', '')
    department = request.GET.get('department', '')
    min_salary = request.GET.get('min_salary', '')
    max_salary = request.GET.get('max_salary', '')

    # Начинаем со всех сотрудников
    employees = Employee.objects.all()

    # Применяем фильтры если они указаны
    if name:
        employees = employees.filter(name__icontains=name)

    if department:
        employees = employees.filter(department__icontains=department)

    if min_salary:
        employees = employees.filter(salary__gte=min_salary)

    if max_salary:
        employees = employees.filter(salary__lte=max_salary)


    return render(request, 'search.html', {
        'employees': employees,
        'form_data': request.GET  # Сохраняем введенные данные
    })