from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# The 4 main lifts that have tested 1RMs
MAIN_LIFTS = [
    "Trap Bar Deadlift",
    "Back Squat",
    "Bench Press",
    "Power Clean",
]

# Which day each main lift belongs to
MAIN_LIFT_DAYS = {
    "Trap Bar Deadlift": "leg_b",
    "Back Squat":        "leg_a",
    "Bench Press":       "arm_a",
    "Power Clean":       "arm_b",
}


class MuscleGroup(Base):
    __tablename__ = "muscle_groups"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    body_region = Column(String, nullable=False)

    exercises = relationship(
        "Exercise",
        foreign_keys="[Exercise.primary_muscle_group_id]",
        back_populates="primary_muscle_group"
    )


class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    primary_muscle_group_id = Column(Integer, ForeignKey("muscle_groups.id"), nullable=True)
    secondary_muscle_group_id = Column(Integer, ForeignKey("muscle_groups.id"), nullable=True)
    workout_day = Column(String, nullable=False)
    default_sets = Column(Integer, default=3)
    default_reps = Column(Integer, default=10)
    default_weight = Column(Float, default=45.0)
    bodyweight = Column(Boolean, default=False)
    notes = Column(String, nullable=True)

    # Main lift linkage — if set, this is an auxiliary exercise
    is_main_lift = Column(Boolean, default=False)
    last_set_to_failure = Column(Boolean, default=False)  # Last set is AMRAP
    parent_lift_name = Column(String, nullable=True)   # e.g. "Bench Press"
    parent_lift_pct = Column(Float, nullable=True)     # e.g. 0.35 (35% of parent 1RM)

    primary_muscle_group = relationship(
        "MuscleGroup", foreign_keys=[primary_muscle_group_id],
        back_populates="exercises"
    )
    secondary_muscle_group = relationship(
        "MuscleGroup", foreign_keys=[secondary_muscle_group_id]
    )
    strength_profiles = relationship("StrengthProfile", back_populates="exercise")
    workout_sets = relationship("WorkoutSet", back_populates="exercise")
    set_schemes = relationship(
        "SetScheme", back_populates="exercise",
        cascade="all, delete-orphan",
        order_by="SetScheme.set_number"
    )
