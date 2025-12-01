from django.db import models

# Create your models here.
class Prof(models.Model):
    name = models.CharField(max_length = 100)
    def __str__(self):
        return self.name


class Tiacher(models.Model):
    name = models.CharField(max_length = 100)
    def __str__(self):
        return self.name

class Sinif(models.Model):
    nama = models.CharField(max_length = 100)
    count_childrn = models.IntegerField(default=0)
    tiacher = models.ForeignKey(Tiacher, on_delete = models.CASCADE)
    prof = models.ForeignKey(Prof, on_delete = models.CASCADE)
