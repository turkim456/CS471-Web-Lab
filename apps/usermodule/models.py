from django.db import models


class Address(models.Model):
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.city


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveSmallIntegerField()
    address = models.ForeignKey(Address, on_delete=models.PROTECT, related_name="students")

    def __str__(self):
        return self.name


class Address2(models.Model):
    street = models.CharField(max_length=200)
    city = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.street}, {self.city}"


class Student2(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveSmallIntegerField()
    addresses = models.ManyToManyField(Address2, related_name="students")

    def __str__(self):
        return self.name


class StudentPhoto(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=250, blank=True)
    image = models.ImageField(upload_to="student_photos/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
