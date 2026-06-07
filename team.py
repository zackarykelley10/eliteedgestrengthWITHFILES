from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=True)
    active_template_id = Column(Integer, ForeignKey("workout_templates.id",
                                use_alter=True, name="fk_team_active_template"),
                                nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    athletes = relationship("User", back_populates="team")
    program = relationship("TeamProgram", back_populates="team", uselist=False)
    active_template = relationship("WorkoutTemplate",
                                   foreign_keys=[active_template_id],
                                   post_update=True)
