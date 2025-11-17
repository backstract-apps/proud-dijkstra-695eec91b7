from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/vehicles/id/')
async def get_vehicles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/vehicles/id/')
async def delete_vehicles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_vehicles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/vehicles/')
async def post_vehicles(raw_data: schemas.PostVehicles, db: Session = Depends(get_db)):
    try:
        return await service.post_vehicles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/permit_types/')
async def post_permit_types(raw_data: schemas.PostPermitTypes, db: Session = Depends(get_db)):
    try:
        return await service.post_permit_types(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/applications/')
async def post_applications(raw_data: schemas.PostApplications, db: Session = Depends(get_db)):
    try:
        return await service.post_applications(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/applications/id/')
async def delete_applications_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_applications_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/permit_types/id/')
async def get_permit_types_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_permit_types_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/permit_types/id/')
async def put_permit_types_id(raw_data: schemas.PutPermitTypesId, db: Session = Depends(get_db)):
    try:
        return await service.put_permit_types_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_zones/id/')
async def get_parking_zones_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_zones_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_zones/')
async def post_parking_zones(raw_data: schemas.PostParkingZones, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_zones(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_zones/id/')
async def put_parking_zones_id(raw_data: schemas.PutParkingZonesId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_zones_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_zones/id/')
async def delete_parking_zones_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_zones_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/applications/id/')
async def get_applications_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_applications_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/permit_types/id/')
async def delete_permit_types_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_permit_types_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vehicles/')
async def get_vehicles(db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/applications/id/')
async def put_applications_id(raw_data: schemas.PutApplicationsId, db: Session = Depends(get_db)):
    try:
        return await service.put_applications_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/permit_types/')
async def get_permit_types(db: Session = Depends(get_db)):
    try:
        return await service.get_permit_types(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/vehicles/id/')
async def put_vehicles_id(raw_data: schemas.PutVehiclesId, db: Session = Depends(get_db)):
    try:
        return await service.put_vehicles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_zones/')
async def get_parking_zones(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_zones(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/applications/')
async def get_applications(db: Session = Depends(get_db)):
    try:
        return await service.get_applications(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

