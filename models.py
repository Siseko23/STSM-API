from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

# ---------------- USER ---------------- #

class UserDB(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)

    role = Column(String(20), default="user")

    # One user → many tasks
    tasks = relationship("TaskDB", back_populates="owner", cascade="all, delete")


# ---------------- TASK ---------------- #

class TaskDB(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(255), nullable=False, index=True)
    description = Column(String(500), nullable=True)

    status = Column(String(20), default="pending", index=True)
    priority = Column(String(20), default="low", index=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    # Foreign key → user
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Relationship back to user
    owner = relationship("UserDB", back_populates="tasks")
