import datetime

from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


def add_lab9_data(apps, schema_editor):
    Publisher = apps.get_model("bookmodule", "Publisher")
    Author = apps.get_model("bookmodule", "Author")
    Book = apps.get_model("bookmodule", "Book")
    db = schema_editor.connection.alias
    publishers = {
        name: Publisher.objects.using(db).create(name=name, location=location)
        for name, location in [
            ("North Star Press", "Riyadh"), ("Cedar House", "Jeddah"),
            ("Open Shelf Publishing", "Dammam"),
        ]
    }
    author_cache = {}
    sample_books = [
        ("Continuous Delivery", "J.Humble and D. Farley", 120.0, 3, 7, 5, "North Star Press", "Jez Humble", "2011-08-06"),
        ("Reversing: Secrets of Reverse Engineering", "E. Eilam", 97.0, 2, 5, 4, "Cedar House", "Eldad Eilam", "2005-02-01"),
        ("The Hundred-Page Machine Learning Book", "Andriy Burkov", 100.0, 4, 8, 5, "Open Shelf Publishing", "Andriy Burkov", "2019-01-13"),
        ("Learning Django", "A. Green", 45.0, 1, 12, 3, "North Star Press", "A. Green", "2022-05-10"),
        ("Practical Python", "M. Lee", 65.0, 2, 3, 4, "Cedar House", "M. Lee", "2020-09-18"),
        ("Data Systems", "R. Khan", 80.0, 1, 4, 2, "Open Shelf Publishing", "R. Khan", "2023-03-21"),
    ]
    for title, legacy_author, price, edition, quantity, rating, publisher_name, author_name, pubdate in sample_books:
        book, _ = Book.objects.using(db).get_or_create(
            title=title,
            defaults={
                "author": legacy_author[:50], "price": price, "edition": edition,
                "quantity": quantity, "rating": rating,
                "pubdate": datetime.datetime.fromisoformat(pubdate).replace(tzinfo=datetime.timezone.utc),
                "publisher": publishers[publisher_name],
            },
        )
        book.publisher = publishers[publisher_name]
        book.quantity = quantity
        book.rating = rating
        book.pubdate = datetime.datetime.fromisoformat(pubdate).replace(tzinfo=datetime.timezone.utc)
        book.save(using=db)
        if author_name not in author_cache:
            author_cache[author_name] = Author.objects.using(db).create(name=author_name)
        book.authors.add(author_cache[author_name])


class Migration(migrations.Migration):
    dependencies = [("bookmodule", "0001_initial")]

    operations = [
        migrations.CreateModel(
            name="Author",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=200)),
                ("DOB", models.DateField(null=True)),
            ],
        ),
        migrations.CreateModel(
            name="Publisher",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=200)),
                ("location", models.CharField(max_length=300)),
            ],
        ),
        migrations.AlterField(model_name="book", name="title", field=models.CharField(max_length=100)),
        migrations.AddField(model_name="book", name="quantity", field=models.IntegerField(default=1)),
        migrations.AddField(model_name="book", name="pubdate", field=models.DateTimeField(default=django.utils.timezone.now)),
        migrations.AddField(model_name="book", name="rating", field=models.SmallIntegerField(default=1)),
        migrations.AddField(model_name="book", name="publisher", field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="books", to="bookmodule.publisher")),
        migrations.AddField(model_name="book", name="authors", field=models.ManyToManyField(related_name="books", to="bookmodule.author")),
        migrations.RunPython(add_lab9_data, migrations.RunPython.noop),
    ]
