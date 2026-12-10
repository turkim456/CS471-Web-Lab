from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.db.models import Count
from .forms import Address2Form, AddressForm, Student2Form, StudentForm, StudentPhotoForm
from .models import Address, Address2, Student, Student2, StudentPhoto


def lab8_task7(request):
    city_counts = (
        Student.objects.values("address__city")
        .annotate(student_count=Count("id"))
        .order_by("address__city")
    )
    return render(request, "usermodule/lab8_city_counts.html", {"city_counts": city_counts})


def _form_page(request, model, form_class, form_template, redirect_name, object_id=None, *, image=False):
    instance = get_object_or_404(model, pk=object_id) if object_id is not None else None
    form = form_class(request.POST or None, request.FILES or None, instance=instance)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect(redirect_name)
    return render(request, form_template, {"form": form, "instance": instance, "image": image})


def _delete(request, model, object_id, redirect_name):
    if request.method == "POST":
        get_object_or_404(model, pk=object_id).delete()
    return redirect(redirect_name)


def lab11_students(request):
    return render(request, "usermodule/lab11_students.html", {
        "students": Student.objects.select_related("address").order_by("name"),
        "addresses": Address.objects.order_by("city"),
    })


def lab11_student_add(request):
    return _form_page(request, Student, StudentForm, "usermodule/lab11_form.html", "users.lab11_students")


def lab11_student_edit(request, pk):
    return _form_page(request, Student, StudentForm, "usermodule/lab11_form.html", "users.lab11_students", pk)


@require_POST
def lab11_student_delete(request, pk):
    return _delete(request, Student, pk, "users.lab11_students")


def lab11_address_add(request):
    return _form_page(request, Address, AddressForm, "usermodule/lab11_form.html", "users.lab11_students")


def lab11_address_edit(request, pk):
    return _form_page(request, Address, AddressForm, "usermodule/lab11_form.html", "users.lab11_students", pk)


@require_POST
def lab11_address_delete(request, pk):
    if request.method == "POST":
        address = get_object_or_404(Address, pk=pk)
        try:
            address.delete()
        except ProtectedError:
            messages.error(request, "This address is assigned to a student. Change the student's address before deleting it.")
    return redirect("users.lab11_students")


def lab11_students_many(request):
    return render(request, "usermodule/lab11_students_many.html", {
        "students": Student2.objects.prefetch_related("addresses").order_by("name"),
        "addresses": Address2.objects.order_by("city", "street"),
    })


def lab11_student_many_add(request):
    return _form_page(request, Student2, Student2Form, "usermodule/lab11_form.html", "users.lab11_students_many")


def lab11_student_many_edit(request, pk):
    return _form_page(request, Student2, Student2Form, "usermodule/lab11_form.html", "users.lab11_students_many", pk)


@require_POST
def lab11_student_many_delete(request, pk):
    return _delete(request, Student2, pk, "users.lab11_students_many")


def lab11_address_many_add(request):
    return _form_page(request, Address2, Address2Form, "usermodule/lab11_form.html", "users.lab11_students_many")


def lab11_address_many_edit(request, pk):
    return _form_page(request, Address2, Address2Form, "usermodule/lab11_form.html", "users.lab11_students_many", pk)


@require_POST
def lab11_address_many_delete(request, pk):
    return _delete(request, Address2, pk, "users.lab11_students_many")


def lab11_photos(request):
    photos = StudentPhoto.objects.order_by("-uploaded_at")
    return render(request, "usermodule/lab11_photos.html", {"photos": photos})


def lab11_photo_add(request):
    form = StudentPhotoForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("users.lab11_photos")
    return render(request, "usermodule/lab11_form.html", {"form": form, "image": True})


@require_POST
def lab11_photo_delete(request, pk):
    return _delete(request, StudentPhoto, pk, "users.lab11_photos")
