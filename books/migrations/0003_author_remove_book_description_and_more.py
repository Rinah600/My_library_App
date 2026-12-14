import django.db.models.deletion
from django.db import migrations, models


def connect_authors_to_books(apps, schema_editor):
    Author = apps.get_model('books', 'Author')
    Book = apps.get_model('books', 'Book')

    for book in Book.objects.all():
        author_name = (book.author_name or '').strip()

        if not author_name:
            author_name = 'Unknown'

        author, created = Author.objects.get_or_create(
            name=author_name
        )

        book.author = author
        book.save(update_fields=['author'])


class Migration(migrations.Migration):

    dependencies = [
        ('books', '0002_book_description_book_is_available'),
    ]

    operations = [

        migrations.CreateModel(
            name='Author',
            fields=[
                ('id', models.BigAutoField(
                    auto_created=True,
                    primary_key=True,
                    serialize=False,
                    verbose_name='ID'
                )),
                ('name', models.CharField(max_length=100)),
            ],
        ),

        migrations.RenameField(
            model_name='book',
            old_name='author',
            new_name='author_name',
        ),

        migrations.AddField(
            model_name='book',
            name='author',
            field=models.ForeignKey(
                to='books.author',
                on_delete=django.db.models.deletion.CASCADE,
                null=True,
            ),
        ),

        migrations.RunPython(
            connect_authors_to_books,
            migrations.RunPython.noop,
        ),

        migrations.RemoveField(
            model_name='book',
            name='author_name',
        ),

        migrations.AlterField(
            model_name='book',
            name='author',
            field=models.ForeignKey(
                to='books.author',
                on_delete=django.db.models.deletion.CASCADE,
            ),
        ),
    ]