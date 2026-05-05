from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DailyProgress(BaseModel):
    user_id: int
    progress_date: str
    tasks_total: int
    tasks_completed: int
    streak_day: int
    created_at: Optional[str]=None


class ReadDailyProgress(BaseModel):
    user_id: int
    progress_date: str
    tasks_total: int
    tasks_completed: int
    streak_day: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Lists(BaseModel):
    user_id: int
    name: str
    color: Optional[str]=None
    created_at: Optional[str]=None


class ReadLists(BaseModel):
    user_id: int
    name: str
    color: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    task_id: int
    user_id: int
    remind_at: str
    is_sent: int
    created_at: Optional[str]=None


class ReadReminders(BaseModel):
    task_id: int
    user_id: int
    remind_at: str
    is_sent: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: int
    list_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: str
    status: str
    due_date: Optional[str]=None
    completed_at: Optional[str]=None
    created_at: Optional[str]=None


class ReadTasks(BaseModel):
    user_id: int
    list_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: str
    status: str
    due_date: Optional[str]=None
    completed_at: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    user_id: Union[int, float] = Field(...)
    list_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    due_date: Optional[str]=None
    completed_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLists(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyProgress(BaseModel):
    user_id: Union[int, float] = Field(...)
    progress_date: str = Field(..., max_length=100)
    tasks_total: Union[int, float] = Field(...)
    tasks_completed: Union[int, float] = Field(...)
    streak_day: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyProgressId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    progress_date: str = Field(..., max_length=100)
    tasks_total: Union[int, float] = Field(...)
    tasks_completed: Union[int, float] = Field(...)
    streak_day: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReminders(BaseModel):
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    remind_at: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    remind_at: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    list_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    due_date: Optional[str]=None
    completed_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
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


class GetListsIdQueryParams(BaseModel):
    """Query parameter validation for get_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyProgressIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyProgressIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
