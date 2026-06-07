from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    bodyweight = Column(Float, nullable=True)
    notes = Column(String, nullable=True)
    team_id = Column(Integer, ForeignKey("teams.id"), nullable=True)

    team = relationship("Team", back_populates="athletes")
    strength_profiles = relationship("StrengthProfile", back_populates="user",
                                     cascade="all, delete-orphan")
    workout_sessions = relationship("WorkoutSession", back_populates="user",
                                    cascade="all, delete-orphan")
