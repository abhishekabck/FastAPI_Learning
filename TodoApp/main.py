from fastapi import FastAPI
from .routers import auth, todos, admin, users
from .database import engine
from .models import Base

app = FastAPI()

Base.metadata.create_all(bind=engine)

# this endpoint simply checks if everything is working or not
@app.get('/healthy')
def health_check():
    return {'status': 'healthy'}


app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)