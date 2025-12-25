from rest_framework import serializers

from .models import User


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    is_seller = serializers.BooleanField(required=False)

    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")
        confirm_password = attrs.get("confirm_password")

        if not username or not password or not confirm_password:
            raise serializers.ValidationError("Не все поля заполнены")

        if len(username) < 3 or len(username) >= 50:
            raise serializers.ValidationError(
                "Длина пароля должна быть от 3 до 50 символов"
            )

        if password != confirm_password:
            raise serializers.ValidationError("Парли не совпадают")

        attrs.pop("confirm_password")

        return attrs

    def create(self, validate_data):
        return User.objects.create_user(**validate_data)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")

        if not username or not password:
            raise serializers.ValidationError("Не все поля заполнены")

        return attrs


class ProfileSerializer(serializers.ModelSerializer):
    pass