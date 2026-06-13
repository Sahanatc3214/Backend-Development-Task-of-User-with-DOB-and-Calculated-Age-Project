from rest_framework import serializers
from .models import users


class detailserialize(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    
    class Meta:
        model = users
        fields = ['id', 'name', 'dob', 'age']