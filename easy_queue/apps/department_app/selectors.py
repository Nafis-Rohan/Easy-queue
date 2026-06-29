from apps.department_app.models import Department


def get_all_departments():
    return Department.objects.all()


def get_department_by_id(department_id):
    return Department.objects.get(id=department_id)