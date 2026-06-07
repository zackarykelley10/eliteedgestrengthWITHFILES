from sqlalchemy import Column, Integer, Float, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class WorkoutSession(Base):
    __tablename__ = "workout_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    workout_day = Column(String, nullable=False)          # "arm_a", "leg_a", "arm_b", "leg_b"
    date = Column(DateTime, default=datetime.utcnow)
    completed = Column(Boolean, default=False)
    notes = Column(String, nullable=True)

    user = relationship("User", back_populates="workout_sessions")
    sets = relationship("WorkoutSet", back_populates="session", cascade="all, delete-orphan")


class WorkoutSet(Base):
    __tablename__ = "workout_sets"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("workout_sessions.id"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id"), nullable=False)

    set_number = Column(Integer, nullable=False)          # 1, 2, 3...
    prescribed_weight = Column(Float, nullable=True)      # What the app recommended
    prescribed_reps = Column(Integer, nullable=True)
    actual_weight = Column(Float, nullable=True)          # What the user actually did
    actual_reps = Column(Integer, nullable=True)
    completed = Column(Boolean, default=False)

    session = relationship("WorkoutSession", back_populates="sets")
    exercise = relationship("Exercise", back_populates="workout_sets")
