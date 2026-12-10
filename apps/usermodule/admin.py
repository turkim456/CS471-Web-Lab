from django.contrib import admin
from .models import Address, Student

admin.site.register(Address)
admin.site.register(Student)
from django.contrib import admin

from .models import Address, Address2, Student, Student2, StudentPhoto

admin.site.register([Address, Student, Address2, Student2, StudentPhoto])
