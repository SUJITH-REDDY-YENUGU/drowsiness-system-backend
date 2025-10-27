from app.db.base import Base
from sqlalchemy import Integer,Column,String,DateTime
from datetime import datetime,timezone

class DrowsinessEvent(Base):
    __tablename__="drowsiness_events"
    id=Column(Integer,primary_key=True,index=True)
    source=Column(String,nullable=False)
    timestamp=Column(DateTime,default=datetime.now(timezone.utc))
    status=Column(String,default="drowsy")

