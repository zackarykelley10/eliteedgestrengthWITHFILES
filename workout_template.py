from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class WorkoutTemplate(Base):
    """
    A named, saveable workout program — a snapshot of exercises + per-set schemes
    across all 4 training days. Can be assigned to any team at any time.
    """
    __tablename__ = "workout_templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)           # e.g. "June Strength Block"
    description = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    exercises = relationship("TemplateExercise", back_populates="template",
                             cascade="all, delete-orphan",
                             order_by="TemplateExercise.workout_day, TemplateExercise.order")


class TemplateExercise(Base):
    """
    One exercise slot within a WorkoutTemplate.
    Stores the exercise identity + its per-set scheme at the time of saving.
    """
    __tablename__ = "template_exercises"

    id = Column(Integer, primary_key=True, index=True)
    template_id = Column(Integer, ForeignKey("workout_templates.id"), nullable=False)
    exercise_name = Column(String, nullable=False)
    muscle_group = Column(String, nullable=True)
    workout_day = Column(String, nullable=False)    # arm_a / leg_a / arm_b / leg_b
    order = Column(Integer, default=0)

    template = relationship("WorkoutTemplate", back_populates="exercises")
    sets = relationship("TemplateSet", back_populates="exercise",
                        cascade="all, delete-orphan",
                        order_by="TemplateSet.set_number")


class TemplateSet(Base):
    """
    One set within a TemplateExercise — reps + intensity at time of save.
    """
    __tablename__ = "template_sets"

    id = Column(Integer, primary_key=True, index=True)
    template_exercise_id = Column(Integer, ForeignKey("template_exercises.id"), nullable=False)
    set_number = Column(Integer, nullable=False)
    reps = Column(Integer, nullable=False)
    intensity_pct = Column(Float, nullable=False)   # fraction of training max

    exercise = relationship("TemplateExercise", back_populates="sets")
