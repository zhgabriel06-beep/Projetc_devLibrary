from http import HTTPStatus

from fastapi import APIRouter, Depends, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import select

from fast_zero.database import Session, get_session
from fast_zero.models import User
from fast_zero.schemas import UserPublic, UserSchema
from fast_zero.security import get_current_user, get_password_hash

router = APIRouter(prefix='/users', tags=['users'])


@router.post('/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema, session: Session = Depends(get_session)):
    """
    Create a new user in the database.

    Args:
        user (UserSchema): The user data to be created.
        session (Session): The database session.

    Returns:
        UserSchema: The created user data.
    """
    # Assuming you have a User model defined in your models.py
    db_user = session.scalar(select(User).where(User.email == user.email))
    if db_user:
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT, detail='User already exists'
        )

    data = user.model_dump()
    data['password'] = get_password_hash(data['password'])
    new_user = User(**data)

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user


@router.get('/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublic)
def get_user(user_id: int, session: Session = Depends(get_session)):
    """
    Retrieve a user by their ID.

    Args:
        user_id (int): The ID of the user to retrieve.
        session (Session): The database session.

    Returns:
        UserPublic: The retrieved user data.
    """
    user = session.scalar(select(User).where(User.id == user_id))
    if not user:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found'
        )
    return user


@router.get('/', status_code=HTTPStatus.OK, response_model=list[UserPublic])
def get_all_users(session: Session = Depends(get_session)):
    """
    Retrieve all users from the database.

    Args:
        session (Session): The database session.
    """
    users = session.scalars(select(User)).all()
    return users


@router.delete('/{user_id}', status_code=HTTPStatus.OK)
def delete_user(
    user_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    """
    Delete a user by their ID.

    Args:
        user_id (int): The ID of the user to delete.
        session (Session): The database session.
        current_user (User): The currently authenticated user.

    Returns:
        None
    """
    user = session.scalar(select(User).where(User.id == user_id))

    if not user:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='User not found',
        )

    if current_user.id != user_id:
        raise HTTPException(
            status_code=HTTPStatus.FORBIDDEN,
            detail='You are not authorized to delete this user',
        )

    session.delete(user)
    session.commit()
