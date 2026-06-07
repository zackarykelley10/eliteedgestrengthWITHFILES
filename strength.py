from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class StrengthProfile(Base):
    __tablename__ = "strength_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id"), nullable=False)

    estimated_1rm = Column(Float, nullable=False)         # Brzycki-calculated 1RM
    training_max = Column(Float, nullable=False)          # 90% of 1RM — used for prescriptions
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="strength_profiles")
    exercise = relationship("Exercise", back_populates="strength_profiles")
