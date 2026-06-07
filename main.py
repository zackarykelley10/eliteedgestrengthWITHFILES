from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.base import BaseHTTPMiddleware
from sqlalchemy.orm import Session
from datetime import datetime
import os
import sys

# ── Resolve BASE_DIR (templates/static) and APP_DIR (data/db) ────────────────
# Launcher sets these env vars before importing us, so always use them when
# available — that guarantees both the double-click and command-prompt cases
# resolve to the right folders.
if os.environ.get("EES_APP_DIR"):
    APP_DIR  = os.environ["EES_APP_DIR"]
    BASE_DIR = os.environ["EES_BASE_DIR"]
elif getattr(sys, 'frozen', False):
    APP_DIR  = os.path.dirname(os.path.abspath(sys.executable))
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    APP_DIR  = BASE_DIR

# Working directory must be APP_DIR so SQLite relative paths resolve correctly
os.chdir(APP_DIR)

from database import init_db, get_db
from routers import users, workouts
from routers import coach as coach_router
from routers import print_routes
from routers import athlete as athlete_router
from routers import teams as teams_router
from routers import program as program_router
from services.seeder import seed_database
from services.auth import seed_default_coach, get_current_coach
from services.auth_deps import get_coach_from_cookie
from models.exercise import Exercise
from models.workout import WorkoutSession


# ── Auth gate middleware ──────────────────────────────────────────────────────

class AuthGateMiddleware(BaseHTTPMiddleware):
    """
    Every request passes through here.
    If no valid coach session cookie → redirect to /coach/login.
    Static files and the login route itself are exempt.
    """

    EXEMPT_PREFIXES = ("/coach/login", "/static", "/favicon")

    async def dispatch(self, request: Request, call_next):
        path = request.url.path

        if any(path.startswith(p) for p in self.EXEMPT_PREFIXES):
            return await call_next(request)

        token = request.cookies.get("coach_session")
        if not token:
            return RedirectResponse(url="/coach/login", status_code=302)

        from database import SessionLocal
        db = SessionLocal()
        try:
            coach = get_current_coach(token, db)
        finally:
            db.close()

        if not coach:
            response = RedirectResponse(url="/coach/login", status_code=302)
            response.delete_cookie("coach_session")
            return response

        return await call_next(request)


# ── Lifespan ──────────────────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    from database import SessionLocal
    db = SessionLocal()
    try:
        seed_database(db)
        seed_default_coach(db)
        from services.program_seeder import seed_program
        seed_program(db)
    finally:
        db.close()
    yield


# ── App ───────────────────────────────────────────────────────────────────────

app = FastAPI(
    title="Elite Edge Strength",
    description="Elite Edge Strength — Football Off-Season Training System",
    lifespan=lifespan,
)

app.add_middleware(AuthGateMiddleware)

app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

app.include_router(users.router)
app.include_router(workouts.router)
app.include_router(coach_router.router)
app.include_router(print_routes.router)
app.include_router(athlete_router.router)
app.include_router(teams_router.router)
app.include_router(program_router.router)


# ── Root route ────────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    from models.user import User
    coach = get_coach_from_cookie(request, db)
    users_list = db.query(User).order_by(User.name).all()
    exercise_count = db.query(Exercise).count()
    total_sessions = db.query(WorkoutSession).filter(
        WorkoutSession.completed == True).count()
    return templates.TemplateResponse(request, "index.html", {
        "users": users_list,
        "exercise_count": exercise_count,
        "total_sessions": total_sessions,
        "coach": coach,
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
