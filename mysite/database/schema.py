from pydantic import BaseModel
from typing import Optional
from .models import StatusChoices
from datetime import date, datetime


class User(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date

class UserOutSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date

class UserInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date

class UserLoginSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date


class CategoryOutSchema(BaseModel):
    category_image: str
    category_name: str

class CategoryInputSchema(BaseModel):
    category_image: str
    category_name: str

class SubCategoryOutSchema(BaseModel):
    sub_category_name: str
    category_id: int

class SubCategoryInputSchema(BaseModel):
    id: int
    sub_category_name: str
    category_id: int

class Product(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: float
    article_number: int
    video:Optional[str]
    product_type:bool
    create_date: date

class ProductInputSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: float
    article_number: int
    video:Optional[str]
    product_type:bool
    create_date: date

class ProductOutSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: float
    article_number: int
    video:Optional[str]
    product_type:bool
    create_date: date


class ProductImage(BaseModel):
    id: int
    image: str
    product_id: int

class Review(BaseModel):
    id: int
    user_id: int
    text: str
    product_id: int
    stars:int

class RefreshToken(BaseModel):
    id: int
    user_id: int
    token: str
    credited_date: datetime