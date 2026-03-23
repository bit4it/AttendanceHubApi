# local modules.
from .models import *
from exceptions.restapi import CustomAPIException
from .queries import *
from apps.accounts.decorators import manager_role_required

def create_user(*, email: str, password: str, **validated_data) -> CustomUser:
    """
    Create a new user with the given email and password.

    Args:
        email (str): The email address of the new user.
        password (str): The password for the new user.
        **validated_data: Additional validated data to create the user.

    Returns:
        CustomUser: The newly created user object.

    Raises:
        CustomAPIException: If a user with the given email already exists.
    """
    user = get_user_by_email(email=email)

    if user:
        raise CustomAPIException( error_code="EmailAlreadyExist")

    user = CustomUser.objects.create(email=email, **validated_data)
    user.set_password(password)
    user.save()

    return user


def update_user(*, user: CustomUser, **validated_data) -> CustomUser:
    """
    Update an existing user with the given validated data.

    Args:
        user (CustomUser): The user object to update.
        **validated_data: The fields and values to update the user with.

    Returns:
        CustomUser: The updated user object.

    Raises:
        None
    """
    for field, value in validated_data.items():
        setattr(user, field, value)

    user.save()

    return user
