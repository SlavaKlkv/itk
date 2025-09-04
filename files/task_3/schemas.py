import re
from datetime import date, datetime
from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


def to_camel_case(string: str) -> str:
    parts = string.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])


class DealType(str, Enum):
    purchase = 'покупка'
    sale = 'продажа'


class BaseEntity(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    description: str | None = Field(default=None)

    model_config = ConfigDict(
        alias_generator=to_camel_case,
        populate_by_name=True,
    )


class User(BaseEntity):
    title: str = Field(default='Пользователь')
    name: str = Field(
        ..., min_length=1, description='Имя пользователя не может быть пустым'
    )
    username: str = Field(default_factory=lambda: f'user_{uuid4().hex[:8]}')
    age: int = Field(
        ..., gt=0, description='Возраст должен быть положительным'
    )
    is_supervisor: bool
    email: EmailStr
    phone_number: str

    @field_validator('phone_number')
    @classmethod
    def validate_phone_number(cls, v: str) -> str:
        pattern = re.compile(r'^\+7\s\(\d{3}\)\s\d{3}-\d{2}-\d{2}$')
        if not pattern.match(v):
            raise ValueError(
                'Номер телефона должен соответствовать '
                'формату +7 (000) 000-00-00'
            )
        return v


class Deal(BaseEntity):
    title: str = Field(default='Сделка')
    comment: str | None = None
    created_at: datetime = Field(default_factory=datetime.now)
    persons_in_charge: list[User] = Field(default_factory=list)
    deal_type: DealType

    @field_validator('created_at')
    @classmethod
    def validate_created_at(cls, v: datetime) -> datetime:
        if v.date() < date.today():
            raise ValueError(
                'Дата создания не может быть раньше сегодняшнего дня'
            )
        return v
