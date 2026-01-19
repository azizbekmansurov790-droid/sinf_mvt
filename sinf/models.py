import random
from django.db import models


class Student(models.Model):
    ism = models.CharField(max_length=100, verbose_name="Ism")
    familiya = models.CharField(max_length=100, verbose_name="Familiya")
    yosh = models.IntegerField(verbose_name="Yosh", blank=True, null=True)
    rasm = models.ImageField(upload_to='students/', blank=True, null=True, verbose_name="Rasm")
    manzil = models.TextField(blank=True, verbose_name="Manzil")
    telefon = models.CharField(max_length=20, blank=True, verbose_name="Telefon")
    yaratilgan_sana = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")

    def get_subject_percentages(self):
        """18 ta fan uchun random foiz qaytaradi"""
        subjects = [
            "Matematika", "Fizika", "Kimyo", "Biologiya",
            "Ingliz tili", "Rus tili", "O'zbek tili", "Adabiyot",
            "Tarix", "Geografiya", "Informatika", "Jismoniy tarbiya",
            "Chizmachilik", "Musiqa", "Texnologiya", "Iqtisod",
            "Huquq", "Ekologiya"
        ]
        return {subject: 94 for subject in subjects}

    def __str__(self):
        return f"{self.ism} {self.familiya}"

    class Meta:
        verbose_name = "O'quvchi"
        verbose_name_plural = "O'quvchilar"
        ordering = ['familiya', 'ism']


class ClassInfo(models.Model):
    sinf_nomi = models.CharField(max_length=50, verbose_name="Sinf nomi", default="8-G")
    oquvchilar_soni = models.IntegerField(
        verbose_name="O'quvchilar soni",
        default=0,
        help_text="0 dan 100 gacha"
    )
    yaratilgan_sana = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")

    def __str__(self):
        return f"{self.sinf_nomi} - {self.oquvchilar_soni} o'quvchi"

    class Meta:
        verbose_name = "Sinf ma'lumoti"
        verbose_name_plural = "Sinf ma'lumotlari"


class Blog(models.Model):
    sarlavha = models.CharField(max_length=200, verbose_name="Sarlavha")
    muallif = models.CharField(max_length=100, verbose_name="Muallif")
    matn = models.TextField(verbose_name="Matn")
    rasm = models.ImageField(upload_to='blog/', blank=True, null=True, verbose_name="Rasm")
    yaratilgan_sana = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")
    yangilangan_sana = models.DateTimeField(auto_now=True, verbose_name="Yangilangan sana")

    def __str__(self):
        return self.sarlavha

    class Meta:
        verbose_name = "Blog"
        verbose_name_plural = "Bloglar"
        ordering = ['-yaratilgan_sana']


class Rasm(models.Model):
    nom = models.CharField(max_length=200, verbose_name="Nom")
    rasm = models.ImageField(upload_to='rasmlar/', verbose_name="Rasm")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Rasm"
        verbose_name_plural = "Rasmlar"
        ordering = ['-created']