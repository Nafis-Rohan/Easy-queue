from apps.counter_app.models import Counter


def get_all_counters():
    return Counter.objects.select_related('department').all()


def get_open_counters(department_id):
    return Counter.objects.select_related('department').filter(
        department_id=department_id,
        status=Counter.Status.OPEN
    )