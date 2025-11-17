from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    license_plate = Column(String, primary_key=False )
    make = Column(String, primary_key=False )
    model = Column(String, primary_key=False )
    color = Column(String, primary_key=False )
    registration_expiry = Column(Date, primary_key=False )
    is_primary = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class PermitTypes(Base):
    __tablename__ = 'permit_types'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    cost = Column(Float, primary_key=False )
    duration_days = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingZones(Base):
    __tablename__ = 'parking_zones'
    id = Column(Integer, primary_key=True, autoincrement=True )
    zone_name = Column(String, primary_key=False )
    total_spots = Column(Integer, primary_key=False )
    current_occupancy = Column(Integer, primary_key=False )
    is_restricted = Column(Integer, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Applications(Base):
    __tablename__ = 'applications'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    vehicle_id = Column(Integer, primary_key=False )
    permit_type_id = Column(Integer, primary_key=False )
    parking_zone_id = Column(Integer, primary_key=False )
    application_date = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    rejection_reason = Column(String, primary_key=False )
    start_date = Column(Date, primary_key=False )
    expiry_date = Column(Date, primary_key=False )
    is_paid = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


