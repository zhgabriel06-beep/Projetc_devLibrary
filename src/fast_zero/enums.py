from enum import Enum


class BookStatus(str, Enum):
    WANT_TO_READ = 'want_to_read'
    READING = 'reading'
    COMPLETED = 'completed'


class UserStatus(str, Enum):
    USER = 'Common'
    USER_PREMIUM = 'Premium'
