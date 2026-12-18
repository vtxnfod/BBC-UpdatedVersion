from rest_framework import serializers
from  SA.models import Category



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", 'name', 'slug', 'is_showed']






