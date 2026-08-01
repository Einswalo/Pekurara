import uuid
from sqlalchemy import Column, String, Numeric, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.database import Base

class Offer(Base):
    __tablename__ = "offers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    negotiation_id = Column(UUID(as_uuid=True), ForeignKey("negotiations.id"), nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)
    made_by = Column(String, nullable=False)  # traveler or provider
    created_at = Column(DateTime(timezone=True), server_default=func.now())
