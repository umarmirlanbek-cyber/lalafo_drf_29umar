from django.db import models
from django.db.models import TextField, CharField, ForeignKey
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.fields import BooleanField, ImageField


class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField(upload_to='photo_category/')

    def __str__(self):
        return f'{self.category_name}'

class Product(models.Model):
    product_name = models.CharField(max_length=64)
    price = models.DecimalField(max_digits=10 , decimal_places=2)
    product_type = models.BooleanField()
    description = models.TextField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    owner = models.CharField(max_length=32)
    product_image = models.ImageField(upload_to='product_photo/')
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.product_name} {self.price}'