from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    units_preference: Optional[str]=None
    current_weight_kg: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    units_preference: Optional[str]=None
    current_weight_kg: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class DailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    steps_count: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[float]=None
    weight_recorded_kg: Optional[float]=None
    updated_at: Optional[Any]=None


class ReadDailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    steps_count: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[float]=None
    weight_recorded_kg: Optional[float]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Goals(BaseModel):
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadGoals(BaseModel):
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealEntries(BaseModel):
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadMealEntries(BaseModel):
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    user_id: Optional[int]=None
    reminder_type: Optional[str]=None
    scheduled_time: Optional[str]=None
    is_enabled: Optional[int]=None
    created_at: Optional[Any]=None


class ReadReminders(BaseModel):
    user_id: Optional[int]=None
    reminder_type: Optional[str]=None
    scheduled_time: Optional[str]=None
    is_enabled: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMealEntries(BaseModel):
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealEntriesId(BaseModel):
    id: int = Field(...)
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostGoals(BaseModel):
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    steps_count: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[Any]=None
    weight_recorded_kg: Optional[Any]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    units_preference: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    units_preference: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReminders(BaseModel):
    user_id: Optional[int]=None
    reminder_type: Optional[str]=None
    scheduled_time: Optional[str]=None
    is_enabled: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    reminder_type: Optional[str]=None
    scheduled_time: Optional[str]=None
    is_enabled: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    steps_count: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[Any]=None
    weight_recorded_kg: Optional[Any]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
