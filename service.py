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
        return None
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


async def get_tags(db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    settings_json: str = raw_data.settings_json
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "settings_json": settings_json,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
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
    first_name: str = raw_data.first_name
    settings_json: str = raw_data.settings_json
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "settings_json": settings_json,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def get_team_memberships(db: Session):

    query = db.query(models.TeamMemberships)

    team_memberships_all = query.all()
    team_memberships_all = (
        [new_data.to_dict() for new_data in team_memberships_all]
        if team_memberships_all
        else team_memberships_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_all": team_memberships_all},
    }
    return res


async def post_team_memberships(db: Session, raw_data: schemas.PostTeamMemberships):
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "user_id": user_id,
        "created_at": created_at,
        "project_id": project_id,
    }
    new_team_memberships = models.TeamMemberships(**record_to_be_added)
    db.add(new_team_memberships)
    db.commit()
    db.refresh(new_team_memberships)
    team_memberships_inserted_record = new_team_memberships.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_inserted_record": team_memberships_inserted_record},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    owner_id: int = raw_data.owner_id
    project_id: int = raw_data.project_id
    assigned_user_id: int = raw_data.assigned_user_id
    title: str = raw_data.title
    due_date: str = convert_to_datetime(raw_data.due_date)
    priority_level: int = raw_data.priority_level
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "due_date": due_date,
        "owner_id": owner_id,
        "created_at": created_at,
        "project_id": project_id,
        "is_completed": is_completed,
        "priority_level": priority_level,
        "assigned_user_id": assigned_user_id,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    project_id: int = raw_data.project_id
    assigned_user_id: int = raw_data.assigned_user_id
    title: str = raw_data.title
    due_date: str = convert_to_datetime(raw_data.due_date)
    priority_level: int = raw_data.priority_level
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "due_date": due_date,
            "owner_id": owner_id,
            "created_at": created_at,
            "project_id": project_id,
            "is_completed": is_completed,
            "priority_level": priority_level,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    task_tags_one = query.first()

    task_tags_one = (
        (
            task_tags_one.to_dict()
            if hasattr(task_tags_one, "to_dict")
            else vars(task_tags_one)
        )
        if task_tags_one
        else task_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_one": task_tags_one},
    }
    return res


async def put_task_tags_task_id(db: Session, raw_data: schemas.PutTaskTagsTaskId):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))
    task_tags_edited_record = query.first()

    if task_tags_edited_record:
        for key, value in {
            "tag_id": tag_id,
            "task_id": task_id,
            "created_at": created_at,
        }.items():
            setattr(task_tags_edited_record, key, value)

        db.commit()
        db.refresh(task_tags_edited_record)

        task_tags_edited_record = (
            task_tags_edited_record.to_dict()
            if hasattr(task_tags_edited_record, "to_dict")
            else vars(task_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_edited_record": task_tags_edited_record},
    }
    return res


async def get_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def put_tags_id(db: Session, raw_data: schemas.PutTagsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "owner_id": owner_id,
            "created_at": created_at,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()
        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def delete_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res


async def get_subtasks_id(db: Session, id: int):

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))

    subtasks_one = query.first()

    subtasks_one = (
        (
            subtasks_one.to_dict()
            if hasattr(subtasks_one, "to_dict")
            else vars(subtasks_one)
        )
        if subtasks_one
        else subtasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_one": subtasks_one},
    }
    return res


async def post_subtasks(db: Session, raw_data: schemas.PostSubtasks):
    task_id: int = raw_data.task_id
    title: str = raw_data.title
    sort_order: int = raw_data.sort_order
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "task_id": task_id,
        "created_at": created_at,
        "sort_order": sort_order,
        "is_completed": is_completed,
    }
    new_subtasks = models.Subtasks(**record_to_be_added)
    db.add(new_subtasks)
    db.commit()
    db.refresh(new_subtasks)
    subtasks_inserted_record = new_subtasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_inserted_record": subtasks_inserted_record},
    }
    return res


async def put_subtasks_id(db: Session, raw_data: schemas.PutSubtasksId):
    id: int = raw_data.id
    task_id: int = raw_data.task_id
    title: str = raw_data.title
    sort_order: int = raw_data.sort_order
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))
    subtasks_edited_record = query.first()

    if subtasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "task_id": task_id,
            "created_at": created_at,
            "sort_order": sort_order,
            "is_completed": is_completed,
        }.items():
            setattr(subtasks_edited_record, key, value)

        db.commit()
        db.refresh(subtasks_edited_record)

        subtasks_edited_record = (
            subtasks_edited_record.to_dict()
            if hasattr(subtasks_edited_record, "to_dict")
            else vars(subtasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_edited_record": subtasks_edited_record},
    }
    return res


async def delete_subtasks_id(db: Session, id: int):

    query = db.query(models.Subtasks)
    query = query.filter(and_(models.Subtasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subtasks_deleted = record_to_delete.to_dict()
    else:
        subtasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_deleted": subtasks_deleted},
    }
    return res


async def get_recurrence_rules_id(db: Session, id: int):

    query = db.query(models.RecurrenceRules)
    query = query.filter(and_(models.RecurrenceRules.id == id))

    recurrence_rules_one = query.first()

    recurrence_rules_one = (
        (
            recurrence_rules_one.to_dict()
            if hasattr(recurrence_rules_one, "to_dict")
            else vars(recurrence_rules_one)
        )
        if recurrence_rules_one
        else recurrence_rules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recurrence_rules_one": recurrence_rules_one},
    }
    return res


async def post_recurrence_rules(db: Session, raw_data: schemas.PostRecurrenceRules):
    task_id: int = raw_data.task_id
    rule_type: str = raw_data.rule_type
    rule_data: str = raw_data.rule_data
    start_date: str = convert_to_datetime(raw_data.start_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "task_id": task_id,
        "rule_data": rule_data,
        "rule_type": rule_type,
        "created_at": created_at,
        "start_date": start_date,
    }
    new_recurrence_rules = models.RecurrenceRules(**record_to_be_added)
    db.add(new_recurrence_rules)
    db.commit()
    db.refresh(new_recurrence_rules)
    recurrence_rules_inserted_record = new_recurrence_rules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recurrence_rules_inserted_record": recurrence_rules_inserted_record},
    }
    return res


async def put_recurrence_rules_id(db: Session, raw_data: schemas.PutRecurrenceRulesId):
    id: int = raw_data.id
    task_id: int = raw_data.task_id
    rule_type: str = raw_data.rule_type
    rule_data: str = raw_data.rule_data
    start_date: str = convert_to_datetime(raw_data.start_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.RecurrenceRules)
    query = query.filter(and_(models.RecurrenceRules.id == id))
    recurrence_rules_edited_record = query.first()

    if recurrence_rules_edited_record:
        for key, value in {
            "id": id,
            "task_id": task_id,
            "rule_data": rule_data,
            "rule_type": rule_type,
            "created_at": created_at,
            "start_date": start_date,
        }.items():
            setattr(recurrence_rules_edited_record, key, value)

        db.commit()
        db.refresh(recurrence_rules_edited_record)

        recurrence_rules_edited_record = (
            recurrence_rules_edited_record.to_dict()
            if hasattr(recurrence_rules_edited_record, "to_dict")
            else vars(recurrence_rules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recurrence_rules_edited_record": recurrence_rules_edited_record},
    }
    return res


async def delete_recurrence_rules_id(db: Session, id: int):

    query = db.query(models.RecurrenceRules)
    query = query.filter(and_(models.RecurrenceRules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recurrence_rules_deleted = record_to_delete.to_dict()
    else:
        recurrence_rules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recurrence_rules_deleted": recurrence_rules_deleted},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    description: str = raw_data.description
    color_hex: str = raw_data.color_hex
    is_archived: int = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "owner_id": owner_id,
        "color_hex": color_hex,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "is_archived": is_archived,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    description: str = raw_data.description
    color_hex: str = raw_data.color_hex
    is_archived: int = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "owner_id": owner_id,
            "color_hex": color_hex,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "is_archived": is_archived,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_task_tags(db: Session):

    query = db.query(models.TaskTags)

    task_tags_all = query.all()
    task_tags_all = (
        [new_data.to_dict() for new_data in task_tags_all]
        if task_tags_all
        else task_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_all": task_tags_all},
    }
    return res


async def delete_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_tags_deleted = record_to_delete.to_dict()
    else:
        task_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_deleted": task_tags_deleted},
    }
    return res


async def delete_team_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.TeamMemberships)
    query = query.filter(and_(models.TeamMemberships.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        team_memberships_deleted = record_to_delete.to_dict()
    else:
        team_memberships_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_deleted": team_memberships_deleted},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_recurrence_rules(db: Session):

    query = db.query(models.RecurrenceRules)

    recurrence_rules_all = query.all()
    recurrence_rules_all = (
        [new_data.to_dict() for new_data in recurrence_rules_all]
        if recurrence_rules_all
        else recurrence_rules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recurrence_rules_all": recurrence_rules_all},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_team_memberships_user_id(db: Session, user_id: int):

    query = db.query(models.TeamMemberships)
    query = query.filter(and_(models.TeamMemberships.user_id == user_id))

    team_memberships_one = query.first()

    team_memberships_one = (
        (
            team_memberships_one.to_dict()
            if hasattr(team_memberships_one, "to_dict")
            else vars(team_memberships_one)
        )
        if team_memberships_one
        else team_memberships_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_one": team_memberships_one},
    }
    return res


async def put_team_memberships_user_id(
    db: Session, raw_data: schemas.PutTeamMembershipsUserId
):
    user_id: int = raw_data.user_id
    project_id: int = raw_data.project_id
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TeamMemberships)
    query = query.filter(and_(models.TeamMemberships.user_id == user_id))
    team_memberships_edited_record = query.first()

    if team_memberships_edited_record:
        for key, value in {
            "role": role,
            "user_id": user_id,
            "created_at": created_at,
            "project_id": project_id,
        }.items():
            setattr(team_memberships_edited_record, key, value)

        db.commit()
        db.refresh(team_memberships_edited_record)

        team_memberships_edited_record = (
            team_memberships_edited_record.to_dict()
            if hasattr(team_memberships_edited_record, "to_dict")
            else vars(team_memberships_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_memberships_edited_record": team_memberships_edited_record},
    }
    return res


async def get_subtasks(db: Session):

    query = db.query(models.Subtasks)

    subtasks_all = query.all()
    subtasks_all = (
        [new_data.to_dict() for new_data in subtasks_all]
        if subtasks_all
        else subtasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subtasks_all": subtasks_all},
    }
    return res


async def post_tags(db: Session, raw_data: schemas.PostTags):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"name": name, "owner_id": owner_id, "created_at": created_at}
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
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


async def post_task_tags(db: Session, raw_data: schemas.PostTaskTags):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "tag_id": tag_id,
        "task_id": task_id,
        "created_at": created_at,
    }
    new_task_tags = models.TaskTags(**record_to_be_added)
    db.add(new_task_tags)
    db.commit()
    db.refresh(new_task_tags)
    task_tags_inserted_record = new_task_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_inserted_record": task_tags_inserted_record},
    }
    return res
