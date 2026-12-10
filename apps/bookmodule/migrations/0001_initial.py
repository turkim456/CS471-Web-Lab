from django.db import migrations, models


def add_sample_books(apps, schema_editor):
    Book = apps.get_model("bookmodule", "Book")
    Book.objects.bulk_create(
        [
            Book(title="Continuous Delivery", author="J.Humble and D. Farley", price=120.00, edition=3),
            Book(title="Reversing: Secrets of Reverse Engineer", author="E. Eilam", price=97.00, edition=2),
            Book(title="The Hundred-Page Machine Learning Book", author="Andriy Burkov", price=100.00, edition=4),
        ]
    )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Book",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=50)),
                ("author", models.CharField(max_length=50)),
                ("price", models.FloatField(default=0.0)),
                ("edition", models.SmallIntegerField(default=1)),
            ],
        ),
        migrations.RunPython(add_sample_books, migrations.RunPython.noop),
    ]
