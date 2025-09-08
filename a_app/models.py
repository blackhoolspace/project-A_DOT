from django.db import models

# Create your models here.
from django.db import models
from django.utils.text import slugify


# Create your models here.
class Article (models.Model):
    title = models.CharField(max_length=101)
    slug = models.SlugField(blank=True)
    content = models.TextField()
    def save(self,*args,**kwargs):
        if not  self.slug:
            self.slug = slugify(self.title)
        super().save(*args,**kwargs)


    def __str__(self):
        return self.title