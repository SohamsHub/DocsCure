from rest_framework import serializers
from .models import CustomUser, Profile


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'password']

    def create(self, validated_data):
        user = CustomUser(
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        # create a related profile for the new user
        Profile.objects.create(user=user)
        return user
    

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email']



class UserProfileSerializer(serializers.ModelSerializer):
    id = serializers.UUIDField(read_only=True)
    
    class Meta:
        model = Profile
        fields = [
            'id',
            'user',
            'role',
            'profile_picture',
            'first_name',
            'last_name',
            'bio',
            'phone',
            'address',
            'date_of_birth',
            'created_at',
            'updated_at',
            'get_full_name'
        ]