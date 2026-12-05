from pydantic import BaseModel, ConfigDict, EmailStr, Field

from fast_zero.enums import BookStatus


class Message(BaseModel):
    message: str


class UserSchema(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str


class BookSchema(BaseModel):
    title: str
    author: str
    description: str
    rating: int | None = Field(default=None, ge=1, le=5)
    status: BookStatus = BookStatus.WANT_TO_READ


class BookPublic(BookSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int


class Token(BaseModel):
    access_token: str
    token_type: str
