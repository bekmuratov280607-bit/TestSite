from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=28, unique=True)
    category_image = models.ImageField(upload_to='cat_images')

    def __str__(self):
        return f'Категоринин аты: {self.category_name}'

class Product(models.Model):
    product_name = models.CharField(max_length=88)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    phone_number = PhoneNumberField(null=True, blank=True)
    owner = models.CharField(max_length=30)
    image = models.ImageField(upload_to='product_photo')
    product_type = models.BooleanField()
    description = models.TextField()
    created_date = models.DateField(auto_now_add=True)
    title = models.CharField()
    def __str__(self):
        return f'Категоринин аты: {self.product_name}'
