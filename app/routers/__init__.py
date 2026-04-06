import os 
from fastapi import APIRouter
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.utilities import get_flashed_messages

main_router = APIRouter()
static_files = StaticFiles(directory=os.path.join(os.path.dirname(__file__),"..", "static"))
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__),"..", "templates"))
templates.env.globals['get_flashed_messages'] = get_flashed_messages


from .auth import auth_router
main_router.include_router(auth_router)

from .todo import todo_router
main_router.include_router(todo_router)

from .home import home_router
main_router.include_router(home_router)

from .admin import admin_router
main_router.include_router(admin_router)

from .stats import stats_router
main_router.include_router(stats_router)

@stats_router.get("/todo-stats")
async def stats_page(
    request: Request,
    user: AdminDep,
    db: SessionDep
):
    todos = db.exec(select(Todo)).all()
    res = {}
    for todo in todos:
        if todo.user.username in res:
            res[todo.user.username] += 1
        else:
            res[todo.user.username] = 1
    return res
    