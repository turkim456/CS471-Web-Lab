from django.urls import path
from . import views

urlpatterns = [
    path("lab8/task7", views.lab8_task7, name="users.lab8_task7"),
    path("lab11/students", views.lab11_students, name="users.lab11_students"),
    path("lab11/students/add", views.lab11_student_add, name="users.lab11_student_add"),
    path("lab11/students/<int:pk>/edit", views.lab11_student_edit, name="users.lab11_student_edit"),
    path("lab11/students/<int:pk>/delete", views.lab11_student_delete, name="users.lab11_student_delete"),
    path("lab11/addresses/add", views.lab11_address_add, name="users.lab11_address_add"),
    path("lab11/addresses/<int:pk>/edit", views.lab11_address_edit, name="users.lab11_address_edit"),
    path("lab11/addresses/<int:pk>/delete", views.lab11_address_delete, name="users.lab11_address_delete"),
    path("lab11/many-to-many", views.lab11_students_many, name="users.lab11_students_many"),
    path("lab11/many-to-many/students/add", views.lab11_student_many_add, name="users.lab11_student_many_add"),
    path("lab11/many-to-many/students/<int:pk>/edit", views.lab11_student_many_edit, name="users.lab11_student_many_edit"),
    path("lab11/many-to-many/students/<int:pk>/delete", views.lab11_student_many_delete, name="users.lab11_student_many_delete"),
    path("lab11/many-to-many/addresses/add", views.lab11_address_many_add, name="users.lab11_address_many_add"),
    path("lab11/many-to-many/addresses/<int:pk>/edit", views.lab11_address_many_edit, name="users.lab11_address_many_edit"),
    path("lab11/many-to-many/addresses/<int:pk>/delete", views.lab11_address_many_delete, name="users.lab11_address_many_delete"),
    path("lab11/photos", views.lab11_photos, name="users.lab11_photos"),
    path("lab11/photos/add", views.lab11_photo_add, name="users.lab11_photo_add"),
    path("lab11/photos/<int:pk>/delete", views.lab11_photo_delete, name="users.lab11_photo_delete"),
]
