from new_folder.security import decode_access_tokens
from new_folder.database import SessionDep
from new_folder.models import Admins,Events,Tickets
from new_folder.dependencies import AdminDep
from new_folder.schema import BookingRead
from fastapi import APIRouter,HTTPException
from sqlalchemy import join,select,update
from sqlalchemy.orm import joinedload,selectinload

router=APIRouter(prefix="/handler",tags=["handler"])

@router.get("/{event_id}/attendees",response_model=list[BookingRead])
def get_attendees(admin:AdminDep,session:SessionDep,event_id:int,active_only:bool|None=None):
    event=session.scalar(select(Events).where(Events.id==event_id,Events.creator_id==admin.id))
    if not event :
        raise HTTPException(status_code=404,detail="Event not found")
    stmt=select(Tickets).where(Tickets.event_id==event.id)
    if active_only:
        stmt=stmt.where(Tickets.cancelled==False)
    
    return session.scalars(stmt).all()

@router.delete("/{Event_id}/{ticket_id}",response_model=BookingRead)
def delete_ticket(session:SessionDep,admin:AdminDep,ticket_id:int,Event_id:int):
    ticket=session.scalar(select(Tickets).join(Events).where(Events.id==Event_id,Events.creator_id==admin.id,Tickets.id==ticket_id))
    if not ticket:
        raise HTTPException(status_code=404,detail="ticket not found")
    stmt=update(Tickets).where(Tickets.id==ticket.id,Tickets.cancelled==False).values(cancelled=True)
    session.execute(stmt)
    state=update(Events).where(Events.id==ticket.event_id).values(available_seats=Events.available_seats+1)
    session.execute(state)
    session.commit()
    session.refresh(ticket)
    return ticket

