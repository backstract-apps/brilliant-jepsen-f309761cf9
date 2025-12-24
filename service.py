from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_budgets_id(db: Session, id: int):

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))

    budgets_one = query.first()

    budgets_one = (
        (
            budgets_one.to_dict()
            if hasattr(budgets_one, "to_dict")
            else vars(budgets_one)
        )
        if budgets_one
        else budgets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_one": budgets_one},
    }
    return res


async def get_transactions(db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def get_goals(db: Session):

    query = db.query(models.Goals)

    goals_all = query.all()
    goals_all = (
        [new_data.to_dict() for new_data in goals_all] if goals_all else goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_all": goals_all},
    }
    return res


async def delete_budgets_id(db: Session, id: int):

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        budgets_deleted = record_to_delete.to_dict()
    else:
        budgets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_deleted": budgets_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    currency_code: str = raw_data.currency_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "created_at_dt": created_at_dt,
        "currency_code": currency_code,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    currency_code: str = raw_data.currency_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at_dt": created_at_dt,
            "currency_code": currency_code,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_budgets_id(db: Session, raw_data: schemas.PutBudgetsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    month_year_dt: datetime.date = convert_to_datetime(raw_data.month_year_dt)
    limit_amount: float = raw_data.limit_amount

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))
    budgets_edited_record = query.first()

    if budgets_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "category_id": category_id,
            "limit_amount": limit_amount,
            "month_year_dt": month_year_dt,
        }.items():
            setattr(budgets_edited_record, key, value)

        db.commit()

        # db.refresh(budgets_edited_record)

        budgets_edited_record = (
            budgets_edited_record.to_dict()
            if hasattr(budgets_edited_record, "to_dict")
            else vars(budgets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_edited_record": budgets_edited_record},
    }
    return res


async def put_categories_id(db: Session, raw_data: schemas.PutCategoriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    type: str = raw_data.type
    color_hex: str = raw_data.color_hex
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "user_id": user_id,
            "color_hex": color_hex,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        # db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_budgets(db: Session):

    query = db.query(models.Budgets)

    budgets_all = query.all()
    budgets_all = (
        [new_data.to_dict() for new_data in budgets_all] if budgets_all else budgets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_all": budgets_all},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    type: str = raw_data.type
    color_hex: str = raw_data.color_hex
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "type": type,
        "user_id": user_id,
        "color_hex": color_hex,
        "created_at_dt": created_at_dt,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    # db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def delete_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    goals_one = query.first()

    goals_one = (
        (goals_one.to_dict() if hasattr(goals_one, "to_dict") else vars(goals_one))
        if goals_one
        else goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_one": goals_one},
    }
    return res


async def post_transactions(db: Session, raw_data: schemas.PostTransactions):
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    amount: float = raw_data.amount
    description: str = raw_data.description
    transaction_date_dt: datetime.date = convert_to_datetime(
        raw_data.transaction_date_dt
    )

    record_to_be_added = {
        "amount": amount,
        "user_id": user_id,
        "category_id": category_id,
        "description": description,
        "transaction_date_dt": transaction_date_dt,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(db: Session, raw_data: schemas.PutTransactionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    amount: float = raw_data.amount
    description: str = raw_data.description
    transaction_date_dt: datetime.date = convert_to_datetime(
        raw_data.transaction_date_dt
    )

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "user_id": user_id,
            "category_id": category_id,
            "description": description,
            "transaction_date_dt": transaction_date_dt,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def post_goals(db: Session, raw_data: schemas.PostGoals):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    target_amount: float = raw_data.target_amount
    current_progress: float = raw_data.current_progress
    target_date_dt: datetime.date = convert_to_datetime(raw_data.target_date_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "target_amount": target_amount,
        "target_date_dt": target_date_dt,
        "current_progress": current_progress,
    }
    new_goals = models.Goals(**record_to_be_added)
    db.add(new_goals)
    db.commit()
    # db.refresh(new_goals)
    goals_inserted_record = new_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_inserted_record": goals_inserted_record},
    }
    return res


async def put_goals_id(db: Session, raw_data: schemas.PutGoalsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    target_amount: float = raw_data.target_amount
    current_progress: float = raw_data.current_progress
    target_date_dt: datetime.date = convert_to_datetime(raw_data.target_date_dt)

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))
    goals_edited_record = query.first()

    if goals_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "target_amount": target_amount,
            "target_date_dt": target_date_dt,
            "current_progress": current_progress,
        }.items():
            setattr(goals_edited_record, key, value)

        db.commit()

        # db.refresh(goals_edited_record)

        goals_edited_record = (
            goals_edited_record.to_dict()
            if hasattr(goals_edited_record, "to_dict")
            else vars(goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_edited_record": goals_edited_record},
    }
    return res


async def delete_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        goals_deleted = record_to_delete.to_dict()
    else:
        goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_deleted": goals_deleted},
    }
    return res


async def post_budgets(db: Session, raw_data: schemas.PostBudgets):
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    month_year_dt: datetime.date = convert_to_datetime(raw_data.month_year_dt)
    limit_amount: float = raw_data.limit_amount

    record_to_be_added = {
        "user_id": user_id,
        "category_id": category_id,
        "limit_amount": limit_amount,
        "month_year_dt": month_year_dt,
    }
    new_budgets = models.Budgets(**record_to_be_added)
    db.add(new_budgets)
    db.commit()
    # db.refresh(new_budgets)
    budgets_inserted_record = new_budgets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_inserted_record": budgets_inserted_record},
    }
    return res
