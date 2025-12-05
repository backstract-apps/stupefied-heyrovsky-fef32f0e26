from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    color_hex: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    color_hex: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    owner_id: Optional[int]=None
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority_level: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    owner_id: Optional[int]=None
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    priority_level: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Subtasks(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadSubtasks(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecurrenceRules(BaseModel):
    task_id: Optional[int]=None
    rule_type: Optional[str]=None
    rule_data: Optional[str]=None
    start_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadRecurrenceRules(BaseModel):
    task_id: Optional[int]=None
    rule_type: Optional[str]=None
    rule_data: Optional[str]=None
    start_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TeamMemberships(BaseModel):
    user_id: int
    project_id: int
    role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTeamMemberships(BaseModel):
    user_id: int
    project_id: int
    role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeamMemberships(BaseModel):
    user_id: int = Field(...)
    project_id: int = Field(...)
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    owner_id: Optional[int]=None
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    priority_level: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    priority_level: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubtasks(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubtasksId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    title: Optional[str]=None
    sort_order: Optional[int]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecurrenceRules(BaseModel):
    task_id: Optional[int]=None
    rule_type: Optional[str]=None
    rule_data: Optional[str]=None
    start_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecurrenceRulesId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    rule_type: Optional[str]=None
    rule_data: Optional[str]=None
    start_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    color_hex: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    color_hex: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeamMembershipsUserId(BaseModel):
    user_id: int = Field(...)
    project_id: int = Field(...)
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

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


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for get_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecurrenceRulesIdQueryParams(BaseModel):
    """Query parameter validation for get_recurrence_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecurrenceRulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recurrence_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTeamMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_team_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetTeamMembershipsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_team_memberships_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
