from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class SetScheme(Base):
    """
    Defines a per-set rep/intensity prescription for a specific exercise.
    Each row = one set within the scheme.

    Example for 3-set pyramid (Bench Press):
        set_number=1, reps=12, intensity_pct=0.65
        set_number=2, reps=10, intensity_pct=0.725
        set_number=3, reps=8,  intensity_pct=0.80

    If no SetScheme rows exist for an exercise, the system falls back to
    the exercise default_sets / default_reps / flat intensity.
    """
    __tablename__ = "set_schemes"

    id = Column(Integer, primary_key=True, index=True)
    exercise_id = Column(Integer, ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False)
    set_number = Column(Integer, nullable=False)   # 1-based
    reps = Column(Integer, nullable=False)
    intensity_pct = Column(Float, nullable=False)  # fraction of training max, e.g. 0.75
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    exercise = relationship("Exercise", back_populates="set_schemes")
