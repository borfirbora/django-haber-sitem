from django.db import models

class Post(models.Model):
    title = models.CharField('Başlık',max_length=200)
    body = models.TextField('Gövde')
    date = models.DateField('Tarih',auto_now_add=True)

    class Meta:
        verbose_name = 'Yazı'
        verbose_name_plural = 'Yazılar'

    def __str__(self):
        return self.title