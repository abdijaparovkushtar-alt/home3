from django.db import models

class Settings(models.Model):
    title = models.CharField(max_length=255, verbose_name="заголовок")
    description = models.TextField(verbose_name="описание")
    image = models.ImageField(verbose_name="фото")

    phone = models.CharField(max_length=20, verbose_name="номер телефона")
    email = models.EmailField(verbose_name="email")
    logo = models.ImageField(upload_to='logo/', verbose_name="логотип")
    icon = models.ImageField(upload_to='icon/', verbose_name="иконка")

    def __str__(self):
        return self.title