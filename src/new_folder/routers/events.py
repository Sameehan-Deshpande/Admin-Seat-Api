from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from new_folder.schema import EventCreate, EventRead, EventUpdate
from new_folder.models import Admins, Events   
from new_folder.database import SessionDep
from new_folder.dependencies import AdminDep

router = APIRouter(prefix="/events", tags=["events"])

@router.get("/",response_model=list[EventRead])
def get_my_events(session:SessionDep,admin:AdminDep):
    events=session.scalars(select(Events).where(Events.creator_id==admin.id)).all()
    if not events:
        raise HTTPException(status_code=404,detail="No events found")
    return events

@router.post("/",response_model=EventRead)
def create_event(session:SessionDep,admin:AdminDep,event:EventCreate):
    new_event=Events(
        title=event.title,
        time=event.time,
        creator_id=admin.id,
        category=event.category.value,
        venue=event.venue,
        total_seats=event.total_seats,
        available_seats=event.total_seats
    )
    session.add(new_event)
    session.commit()
    session.refresh(new_event)
    return new_event
@router.patch("/{event_id}",response_model=EventRead)
def update_event(event_id:int,session:SessionDep,admin:AdminDep,event:EventUpdate):
    stmt=session.scalar(select(Events).where(Events.id==event_id,Events.creator_id==admin.id))
    if not stmt:
        raise HTTPException(status_code=404,detail="Event not found")
    updates = event.model_dump(exclude_unset=True)
    if "total_seats" in updates:
        if updates["total_seats"]<stmt.total_seats - stmt.available_seats:
            raise HTTPException(status_code=400,detail="Total seats cannot be less than booked seats")
        if "category" in updates and updates["category"] is not None:
            updates["category"]=updates["category"].value
    for field, value in updates.items():
        setattr(stmt, field, value)
    session.commit()
    session.refresh(stmt)
    return stmt
@router.delete("/{event_id}",response_model=EventRead)
def delete_event(event_id:int,session:SessionDep,admin:AdminDep):
    stmt=session.scalar(select(Events).where(Events.id==event_id, Events.creator_id==admin.id))
    if not stmt:
        raise HTTPException(status_code=404,detail="Event not found")
    session.delete(stmt)
    session.commit()
    return stmt

