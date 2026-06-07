from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import sys

# ── Determine correct paths for both dev and bundled (PyInstaller) mode ───────

if getattr(sys, 'frozen', False):
    # Running as a bundled .exe — use the folder containing the .exe
    # so the database is writable and persists between runs
    APP_DIR = os.path.dirname(sys.executable)
    BASE_DIR = sys._MEIPASS  # bundled code lives here
else:
    # Running in normal Python dev mode
    APP_DIR = os.path.dirname(os.path.abspath(__file__))
    BASE_DIR = APP_DIR

DATA_DIR = os.path.join(APP_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

DATABASE_URL = f"sqlite:///{os.path.join(DATA_DIR, 'workout_app.db')}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    from models import user, exercise, workout, strength, coach, set_scheme  # noqa: F401
    Base.metadata.create_all(bind=engine)
