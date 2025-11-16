from django.db import models
from django.urls import reverse, NoReverseMatch


class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200, blank=True, verbose_name='URL')
    named_url = models.CharField(max_length=100, blank=True, verbose_name='Named URL')
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE)
    menu_name = models.CharField(max_length=100, help_text='Название меню (например, "main_menu")')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def get_url(self):
        if self.named_url:
            try:
                return reverse(self.named_url)
            except NoReverseMatch:
                return self.url
        return self.url

    def __str__(self):
        return self.name