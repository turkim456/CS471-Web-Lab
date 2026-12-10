from django.shortcuts import render
from django.db.models import Count
from .models import Student


def lab8_task7(request):
    city_counts = (
        Student.objects.values("address__city")
        .annotate(student_count=Count("id"))
        .order_by("address__city")
    )
    return render(request, "usermodule/lab8_city_counts.html", {"city_counts": city_counts})
