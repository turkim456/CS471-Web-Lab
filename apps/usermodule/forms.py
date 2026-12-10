from django import forms

from .models import Address, Address2, Student, Student2, StudentPhoto


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ["city"]


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "age", "address"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["address"].queryset = Address.objects.order_by("city")


class Address2Form(forms.ModelForm):
    class Meta:
        model = Address2
        fields = ["street", "city"]


class Student2Form(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ["name", "age", "addresses"]
        widgets = {"addresses": forms.CheckboxSelectMultiple}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["addresses"].queryset = Address2.objects.order_by("city", "street")
        self.fields["addresses"].required = False


class StudentPhotoForm(forms.ModelForm):
    class Meta:
        model = StudentPhoto
        fields = ["name", "description", "image"]
