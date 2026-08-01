import uuid
from sqlalchemy import Column, String, Numeric, Float, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base

class Listing(Base):
    __tablename__ = "listings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    provider_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    fixed_price = Column(Numeric(10, 2), nullable=False)
    max_discount_pct = Column(Numeric(5, 2), nullable=False, default=0)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    avg_rating = Column(Numeric(3, 2), default=0)
    review_count = Column(Integer, default=0)
