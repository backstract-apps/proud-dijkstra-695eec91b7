from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[datetime.date]=None
    is_primary: Optional[int]=None
    created_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[datetime.date]=None
    is_primary: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class PermitTypes(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    cost: Optional[float]=None
    duration_days: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadPermitTypes(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    cost: Optional[float]=None
    duration_days: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingZones(BaseModel):
    zone_name: Optional[str]=None
    total_spots: Optional[int]=None
    current_occupancy: Optional[int]=None
    is_restricted: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadParkingZones(BaseModel):
    zone_name: Optional[str]=None
    total_spots: Optional[int]=None
    current_occupancy: Optional[int]=None
    is_restricted: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Applications(BaseModel):
    user_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    permit_type_id: Optional[int]=None
    parking_zone_id: Optional[int]=None
    application_date: Optional[Any]=None
    status: Optional[str]=None
    rejection_reason: Optional[str]=None
    start_date: Optional[datetime.date]=None
    expiry_date: Optional[datetime.date]=None
    is_paid: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadApplications(BaseModel):
    user_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    permit_type_id: Optional[int]=None
    parking_zone_id: Optional[int]=None
    application_date: Optional[Any]=None
    status: Optional[str]=None
    rejection_reason: Optional[str]=None
    start_date: Optional[datetime.date]=None
    expiry_date: Optional[datetime.date]=None
    is_paid: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[str]=None
    is_primary: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPermitTypes(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    cost: Optional[Any]=None
    duration_days: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostApplications(BaseModel):
    user_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    permit_type_id: Optional[int]=None
    parking_zone_id: Optional[int]=None
    application_date: Optional[str]=None
    status: Optional[str]=None
    rejection_reason: Optional[str]=None
    start_date: Optional[Any]=None
    expiry_date: Optional[Any]=None
    is_paid: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPermitTypesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    cost: Optional[Any]=None
    duration_days: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingZones(BaseModel):
    zone_name: Optional[str]=None
    total_spots: Optional[int]=None
    current_occupancy: Optional[int]=None
    is_restricted: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingZonesId(BaseModel):
    id: Optional[int]=None
    zone_name: Optional[str]=None
    total_spots: Optional[int]=None
    current_occupancy: Optional[int]=None
    is_restricted: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    permit_type_id: Optional[int]=None
    parking_zone_id: Optional[int]=None
    application_date: Optional[str]=None
    status: Optional[str]=None
    rejection_reason: Optional[str]=None
    start_date: Optional[Any]=None
    expiry_date: Optional[Any]=None
    is_paid: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[Any]=None
    is_primary: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

