from django.db import models


class Dokon(models.Model):
    nomi = models.CharField(max_length=100)
    manzil = models.CharField(max_length=200)

    def __str__(self):
        return self.nomi


class Mahsulot(models.Model):
    nomi = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    dokon = models.ForeignKey(Dokon, on_delete=models.CASCADE, related_name='mahsulotlar')

    def __str__(self):
        return self.nomi