from models.user import (
    create_user,
    get_user_by_email
)

from auth.password import (
    hash_password,
    verify_password
)

from auth.jwt_handler import create_access_token


# Signup
def signup(username, email, password):

    # User already exists?
    user = get_user_by_email(email)

    if user:
        return {
            "success": False,
            "message": "Email already registered."
        }

    hashed_password = hash_password(password)

    create_user(
        username,
        email,
        hashed_password
    )

    return {
        "success": True,
        "message": "User created successfully."
    }


# Login
def login(email, password):

    user = get_user_by_email(email)

    if not user:
        return {
            "success": False,
            "message": "User not found."
        }

    if not verify_password(password, user[3]):
        return {
            "success": False,
            "message": "Invalid password."
        }

    token = create_access_token(
        {
            "email": user[2]
        }
    )

    return {
        "success": True,
        "token": token,
        "username": user[1]
    }