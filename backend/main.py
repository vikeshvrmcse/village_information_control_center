from fastapi import FastAPI
from database import mongodb
from api import auth, users, complaints, works, schemes

app = FastAPI(title="Village Information Control Center")



app.include_router(auth.router)
app.include_router(users.router)
app.include_router(complaints.router)
app.include_router(works.router)
app.include_router(schemes.router)
