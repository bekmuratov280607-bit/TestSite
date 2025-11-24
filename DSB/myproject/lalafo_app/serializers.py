from .models import Category, Product
from rest_framework import seializers

class CategorySerializer(seializers.ModelSerializer):
    class Meta:
