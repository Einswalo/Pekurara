import uuid
from sqlalchemy import Column, String, Numeric, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    listing_id = Column(UUID(as_uuid=True), ForeignKey("listings.id"), nullable=False)
    negotiation_id = Column(UUID(as_uuid=True), ForeignKey("negotiations.id"), nullable=True)
    traveler_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    final_price = Column(Numeric(10, 2), nullable=False)
    status = Column(String, nullable=False, default="confirmed")
    check_in = Column(Date, nullable=False)
    check_out = Column(Date, nullable=False)
