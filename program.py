"""
Program planning models.

ProgramBlock   — A named training phase (e.g. "Month 1 - Anatomical Adaptation")
BlockWeek      — One week within a block defining intensity/volume parameters
BlockExercise  — An exercise slot within a block week with sets/reps/intensity
TeamProgram    — Assigns a sequence of blocks to a team, tracking current position
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class ProgramBlock(Base):
    __tablename__ = "program_blocks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)           # e.g. "Month 1 - Anatomical Adaptation"
    month_number = Column(Integer, nullable=False)  # 1-4
    description = Column(Text, nullable=True)
    coaching_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    weeks = relationship("BlockWeek", back_populates="block",
                         cascade="all, delete-orphan",
                         order_by="BlockWeek.week_number")
    team_programs = relationship("TeamProgram", back_populates="current_block")


class BlockWeek(Base):
    __tablename__ = "block_weeks"

    id = Column(Integer, primary_key=True, index=True)
    block_id = Column(Integer, ForeignKey("program_blocks.id"), nullable=False)
    week_number = Column(Integer, nullable=False)   # 1-4 within the block
    label = Column(String, nullable=True)           # e.g. "Week 1 - 5s", "Deload"
    notes = Column(Text, nullable=True)

    # Global intensity modifiers for this week
    main_lift_intensity_min = Column(Float, default=0.75)
    main_lift_intensity_max = Column(Float, default=0.80)
    main_lift_sets = Column(Integer, default=4)
    main_lift_reps = Column(Integer, default=5)

    # Auxiliary modifier — multiplied against exercise's base %
    aux_volume_modifier = Column(Float, default=1.0)  # 1.0 = normal, 0.7 = deload

    block = relationship("ProgramBlock", back_populates="weeks")
    exercises = relationship("BlockExercise", back_populates="week",
                             cascade="all, delete-orphan",
                             order_by="BlockExercise.workout_day, BlockExercise.order")


class BlockExercise(Base):
    __tablename__ = "block_exercises"

    id = Column(Integer, primary_key=True, index=True)
    week_id = Column(Integer, ForeignKey("block_weeks.id"), nullable=False)
    exercise_name = Column(String, nullable=False)
    workout_day = Column(String, nullable=False)    # arm_a / leg_a / arm_b / leg_b
    order = Column(Integer, default=0)

    sets = Column(Integer, default=3)
    reps = Column(Integer, default=10)
    intensity_pct = Column(Float, default=0.75)     # of training max or parent 1RM
    superset_group = Column(String, nullable=True)  # e.g. "A", "B" — None = stand-alone
    superset_order = Column(Integer, default=1)     # 1 or 2 within the pair
    last_set_to_failure = Column(Boolean, default=False)
    is_plyometric = Column(Boolean, default=False)  # box jump, broad jump etc
    coaching_note = Column(String, nullable=True)

    week = relationship("BlockWeek", back_populates="exercises")


class TeamProgram(Base):
    __tablename__ = "team_programs"

    id = Column(Integer, primary_key=True, index=True)
    team_id = Column(Integer, ForeignKey("teams.id"), nullable=False, unique=True)
    name = Column(String, nullable=False)           # e.g. "2025 Off-Season"
    created_at = Column(DateTime, default=datetime.utcnow)

    # Current position
    current_block_id = Column(Integer, ForeignKey("program_blocks.id"), nullable=True)
    current_week_number = Column(Integer, default=1)

    team = relationship("Team", back_populates="program")
    current_block = relationship("ProgramBlock", back_populates="team_programs")
    scheduled_blocks = relationship("ScheduledBlock", back_populates="program",
                                    cascade="all, delete-orphan",
                                    order_by="ScheduledBlock.position")


class ScheduledBlock(Base):
    __tablename__ = "scheduled_blocks"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("team_programs.id"), nullable=False)
    block_id = Column(Integer, ForeignKey("program_blocks.id"), nullable=False)
    position = Column(Integer, nullable=False)      # order in the sequence (1, 2, 3...)
    custom_notes = Column(Text, nullable=True)      # coach override notes for this slot

    program = relationship("TeamProgram", back_populates="scheduled_blocks")
    block = relationship("ProgramBlock")
