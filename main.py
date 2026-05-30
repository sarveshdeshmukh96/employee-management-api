from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from routers.employees import router as employee_router
from routers.users import router as user_router

app = FastAPI(
    title="Employee Management API",
    version="1.0.0"
)

# Employee Routes
app.include_router(employee_router)

# User Routes
app.include_router(user_router)


@app.get("/")
def home():
    return RedirectResponse(url="/docs")