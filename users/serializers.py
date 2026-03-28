from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from rest_framework import serializers
from rest_framework.serializers import raise_errors_on_nested_writes
from rest_framework.utils import model_meta

User = get_user_model()


class UsersSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'url')


class UsersCreateSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'first_name', 'last_name', 'url',)
        read_only_fields = ('url',)
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UsersUpdateSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'first_name', 'last_name', 'url',)
        read_only_fields = ('username', 'url',)
        extra_kwargs = {'password': {'write_only': True}}

    def update(self, instance, validated_data):
        raise_errors_on_nested_writes('update', self, validated_data)

        info = model_meta.get_field_info(instance)
        assert all([attr not in info.relations for attr in validated_data])

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if 'password' in validated_data:
            setattr(instance, 'password', make_password(validated_data['password']))

        instance.save()
        return instance


class UsersStatusSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'is_active', 'is_staff', 'is_superuser', 'url',)
        read_only_fields = ('username', 'url',)
