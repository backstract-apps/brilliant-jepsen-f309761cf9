from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    currency_code: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    currency_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    transaction_date_dt: Optional[datetime.date]=None


class ReadTransactions(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    transaction_date_dt: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Budgets(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    month_year_dt: Optional[datetime.date]=None
    limit_amount: Optional[float]=None


class ReadBudgets(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    month_year_dt: Optional[datetime.date]=None
    limit_amount: Optional[float]=None
    class Config:
        from_attributes = True


class Goals(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_amount: Optional[float]=None
    current_progress: Optional[float]=None
    target_date_dt: Optional[datetime.date]=None


class ReadGoals(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_amount: Optional[float]=None
    current_progress: Optional[float]=None
    target_date_dt: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    currency_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    currency_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBudgetsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    month_year_dt: Optional[Any]=None
    limit_amount: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    transaction_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    transaction_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PostGoals(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_amount: Optional[Any]=None
    current_progress: Optional[Any]=None
    target_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    target_amount: Optional[Any]=None
    current_progress: Optional[Any]=None
    target_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PostBudgets(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    month_year_dt: Optional[Any]=None
    limit_amount: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for get_budgets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_budgets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
