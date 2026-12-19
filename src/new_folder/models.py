from sqlalchemy import BigInteger,CheckConstraint, DateTime,ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from new_folder.database import Base
from datetime import datetime, timezone

class Admins(Base):
    __tablename__="admins"
    id:Mapped[int]=mapped_column(primary_key=True)
    phone_number:Mapped[int]=mapped_column(BigInteger, unique=True, index=True, nullable=False)
    admin_name:Mapped[str]
    admin_password:Mapped[str]
class Events(Base):
    __tablename__="events"
    __table_args__=(CheckConstraint("total_seats>0"),CheckConstraint("available_seats<=total_seats"),CheckConstraint("available_seats>=0"))

    id:Mapped[int]=mapped_column(primary_key=True)
    creator_id:Mapped[int]=mapped_column(ForeignKey("admins.id"))
    title:Mapped[str]
    time:Mapped[datetime]=mapped_column(DateTime(timezone=True),nullable=False)
    venue:Mapped[str]
    category:Mapped[str]
    total_seats:Mapped[int]
    available_seats:Mapped[int]
    tickets:Mapped[list["Tickets"]]=relationship(back_populates="event",cascade="all,delete-orphan")
class Tickets(Base):
    __tablename__="tickets"
    
    id:Mapped[int]=mapped_column(primary_key=True)
    attendee_name:Mapped[str]
    event_id:Mapped[int]=mapped_column(ForeignKey("events.id"))
    customer_id:Mapped[int]=mapped_column(ForeignKey("members.id"))
    booked_at:Mapped[datetime]=mapped_column(default=lambda:datetime.now(timezone.utc))
    cancelled:Mapped[bool]=mapped_column(default=False)
    event:Mapped["Events"]=relationship(back_populates="tickets")

class Members(Base):
    __tablename__="members"
    id:Mapped[int]=mapped_column(primary_key=True)
    attendee_name:Mapped[str]
    phone_number:Mapped[int]=mapped_column(BigInteger, unique=True, index=True, nullable=False)
    role:Mapped[str]=mapped_column(default="member",server_default="member")
    hashed_password:Mapped[str]=mapped_column(server_default="")


