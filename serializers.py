from rest_framework import serializers
from .models import Test

class TestSerializer(serializers.ModelSerializer):
    created_by_username = serializers.ReadOnlyField(source='created_by.username')

    class Meta:
        model = Test
        fields = [
            'id', 'title', 'description', 'is_active',
            'time_limit', 'created_by', 'created_by_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_by', 'created_at', 'updated_at']
