from rest_framework import serializers
from  SA.models import Category, New, Comment, Subscribe, Contact



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", 'name', 'slug', 'is_showed']


class NewSerializer(serializers.ModelSerializer):
    class Meta:
        model= New
        fields = ['title', 'description', 'short_description', 'hashtag', 'catogory']
        
        

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields="__all__"
        
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields="__all__"

class SubscribeSerializer(serializers.ModelSerializer):
    class Meta:
            model = Subscribe
            fields="__all__"