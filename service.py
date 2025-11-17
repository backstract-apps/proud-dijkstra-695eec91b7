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


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    registration_expiry: str = raw_data.registration_expiry
    is_primary: int = raw_data.is_primary
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "make": make,
        "color": color,
        "model": model,
        "user_id": user_id,
        "created_at": created_at,
        "is_primary": is_primary,
        "license_plate": license_plate,
        "registration_expiry": registration_expiry,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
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


async def post_permit_types(db: Session, raw_data: schemas.PostPermitTypes):
    name: str = raw_data.name
    description: str = raw_data.description
    cost: float = raw_data.cost
    duration_days: int = raw_data.duration_days
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "cost": cost,
        "name": name,
        "is_active": is_active,
        "created_at": created_at,
        "description": description,
        "duration_days": duration_days,
    }
    new_permit_types = models.PermitTypes(**record_to_be_added)
    db.add(new_permit_types)
    db.commit()
    db.refresh(new_permit_types)
    permit_types_inserted_record = new_permit_types.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permit_types_inserted_record": permit_types_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "phone_number": phone_number,
            "password_hash": password_hash,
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


async def post_applications(db: Session, raw_data: schemas.PostApplications):
    user_id: int = raw_data.user_id
    vehicle_id: int = raw_data.vehicle_id
    permit_type_id: int = raw_data.permit_type_id
    parking_zone_id: int = raw_data.parking_zone_id
    application_date: str = convert_to_datetime(raw_data.application_date)
    status: str = raw_data.status
    rejection_reason: str = raw_data.rejection_reason
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    expiry_date: datetime.date = convert_to_datetime(raw_data.expiry_date)
    is_paid: int = raw_data.is_paid
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "is_paid": is_paid,
        "user_id": user_id,
        "created_at": created_at,
        "start_date": start_date,
        "updated_at": updated_at,
        "vehicle_id": vehicle_id,
        "expiry_date": expiry_date,
        "permit_type_id": permit_type_id,
        "parking_zone_id": parking_zone_id,
        "application_date": application_date,
        "rejection_reason": rejection_reason,
    }
    new_applications = models.Applications(**record_to_be_added)
    db.add(new_applications)
    db.commit()
    db.refresh(new_applications)
    applications_inserted_record = new_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_inserted_record": applications_inserted_record},
    }
    return res


async def delete_applications_id(db: Session, id: int):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        applications_deleted = record_to_delete.to_dict()
    else:
        applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_deleted": applications_deleted},
    }
    return res


async def get_permit_types_id(db: Session, id: int):

    query = db.query(models.PermitTypes)
    query = query.filter(and_(models.PermitTypes.id == id))

    permit_types_one = query.first()

    permit_types_one = (
        (
            permit_types_one.to_dict()
            if hasattr(permit_types_one, "to_dict")
            else vars(permit_types_one)
        )
        if permit_types_one
        else permit_types_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permit_types_one": permit_types_one},
    }
    return res


async def put_permit_types_id(db: Session, raw_data: schemas.PutPermitTypesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    cost: float = raw_data.cost
    duration_days: int = raw_data.duration_days
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.PermitTypes)
    query = query.filter(and_(models.PermitTypes.id == id))
    permit_types_edited_record = query.first()

    if permit_types_edited_record:
        for key, value in {
            "id": id,
            "cost": cost,
            "name": name,
            "is_active": is_active,
            "created_at": created_at,
            "description": description,
            "duration_days": duration_days,
        }.items():
            setattr(permit_types_edited_record, key, value)

        db.commit()
        db.refresh(permit_types_edited_record)

        permit_types_edited_record = (
            permit_types_edited_record.to_dict()
            if hasattr(permit_types_edited_record, "to_dict")
            else vars(permit_types_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permit_types_edited_record": permit_types_edited_record},
    }
    return res


async def get_parking_zones_id(db: Session, id: int):

    query = db.query(models.ParkingZones)
    query = query.filter(and_(models.ParkingZones.id == id))

    parking_zones_one = query.first()

    parking_zones_one = (
        (
            parking_zones_one.to_dict()
            if hasattr(parking_zones_one, "to_dict")
            else vars(parking_zones_one)
        )
        if parking_zones_one
        else parking_zones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_zones_one": parking_zones_one},
    }
    return res


async def post_parking_zones(db: Session, raw_data: schemas.PostParkingZones):
    zone_name: str = raw_data.zone_name
    total_spots: int = raw_data.total_spots
    current_occupancy: int = raw_data.current_occupancy
    is_restricted: int = raw_data.is_restricted
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "zone_name": zone_name,
        "created_at": created_at,
        "description": description,
        "total_spots": total_spots,
        "is_restricted": is_restricted,
        "current_occupancy": current_occupancy,
    }
    new_parking_zones = models.ParkingZones(**record_to_be_added)
    db.add(new_parking_zones)
    db.commit()
    db.refresh(new_parking_zones)
    parking_zones_inserted_record = new_parking_zones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_zones_inserted_record": parking_zones_inserted_record},
    }
    return res


async def put_parking_zones_id(db: Session, raw_data: schemas.PutParkingZonesId):
    id: int = raw_data.id
    zone_name: str = raw_data.zone_name
    total_spots: int = raw_data.total_spots
    current_occupancy: int = raw_data.current_occupancy
    is_restricted: int = raw_data.is_restricted
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingZones)
    query = query.filter(and_(models.ParkingZones.id == id))
    parking_zones_edited_record = query.first()

    if parking_zones_edited_record:
        for key, value in {
            "id": id,
            "zone_name": zone_name,
            "created_at": created_at,
            "description": description,
            "total_spots": total_spots,
            "is_restricted": is_restricted,
            "current_occupancy": current_occupancy,
        }.items():
            setattr(parking_zones_edited_record, key, value)

        db.commit()
        db.refresh(parking_zones_edited_record)

        parking_zones_edited_record = (
            parking_zones_edited_record.to_dict()
            if hasattr(parking_zones_edited_record, "to_dict")
            else vars(parking_zones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_zones_edited_record": parking_zones_edited_record},
    }
    return res


async def delete_parking_zones_id(db: Session, id: int):

    query = db.query(models.ParkingZones)
    query = query.filter(and_(models.ParkingZones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_zones_deleted = record_to_delete.to_dict()
    else:
        parking_zones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_zones_deleted": parking_zones_deleted},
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


async def get_applications_id(db: Session, id: int):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    applications_one = query.first()

    applications_one = (
        (
            applications_one.to_dict()
            if hasattr(applications_one, "to_dict")
            else vars(applications_one)
        )
        if applications_one
        else applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_one": applications_one},
    }
    return res


async def delete_permit_types_id(db: Session, id: int):

    query = db.query(models.PermitTypes)
    query = query.filter(and_(models.PermitTypes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        permit_types_deleted = record_to_delete.to_dict()
    else:
        permit_types_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permit_types_deleted": permit_types_deleted},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "phone_number": phone_number,
        "password_hash": password_hash,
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


async def put_applications_id(db: Session, raw_data: schemas.PutApplicationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    vehicle_id: int = raw_data.vehicle_id
    permit_type_id: int = raw_data.permit_type_id
    parking_zone_id: int = raw_data.parking_zone_id
    application_date: str = convert_to_datetime(raw_data.application_date)
    status: str = raw_data.status
    rejection_reason: str = raw_data.rejection_reason
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    expiry_date: datetime.date = convert_to_datetime(raw_data.expiry_date)
    is_paid: int = raw_data.is_paid
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))
    applications_edited_record = query.first()

    if applications_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "is_paid": is_paid,
            "user_id": user_id,
            "created_at": created_at,
            "start_date": start_date,
            "updated_at": updated_at,
            "vehicle_id": vehicle_id,
            "expiry_date": expiry_date,
            "permit_type_id": permit_type_id,
            "parking_zone_id": parking_zone_id,
            "application_date": application_date,
            "rejection_reason": rejection_reason,
        }.items():
            setattr(applications_edited_record, key, value)

        db.commit()
        db.refresh(applications_edited_record)

        applications_edited_record = (
            applications_edited_record.to_dict()
            if hasattr(applications_edited_record, "to_dict")
            else vars(applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_edited_record": applications_edited_record},
    }
    return res


async def get_permit_types(db: Session):

    query = db.query(models.PermitTypes)

    permit_types_all = query.all()
    permit_types_all = (
        [new_data.to_dict() for new_data in permit_types_all]
        if permit_types_all
        else permit_types_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permit_types_all": permit_types_all},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    registration_expiry: datetime.date = raw_data.registration_expiry
    is_primary: int = raw_data.is_primary
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "color": color,
            "model": model,
            "user_id": user_id,
            "created_at": created_at,
            "is_primary": is_primary,
            "license_plate": license_plate,
            "registration_expiry": registration_expiry,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def get_parking_zones(db: Session):

    query = db.query(models.ParkingZones)

    parking_zones_all = query.all()
    parking_zones_all = (
        [new_data.to_dict() for new_data in parking_zones_all]
        if parking_zones_all
        else parking_zones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_zones_all": parking_zones_all},
    }
    return res


async def get_applications(db: Session):

    query = db.query(models.Applications)

    applications_all = query.all()
    applications_all = (
        [new_data.to_dict() for new_data in applications_all]
        if applications_all
        else applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_all": applications_all},
    }
    return res
