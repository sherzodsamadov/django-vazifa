from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Kategoriya")

    def __str__(self):
        return self.name


class Book(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="books",
        verbose_name="Kategoriya",
    )
    nomi = models.CharField(max_length=200, verbose_name="Kitob nomi")
    author = models.CharField(max_length=100, verbose_name="Muallif")
    published_year = models.IntegerField(verbose_name="Nashr qilingan yili")
    image = models.ImageField(
        upload_to="book_covers/",
        blank=True,
        null=True,
        verbose_name="Kitob muqovasi",
    )
    file = models.FileField(
        upload_to="book_files/",
        blank=True,
        null=True,
        verbose_name="Kitob fayli",
    )

    def __str__(self):
        return self.nomi