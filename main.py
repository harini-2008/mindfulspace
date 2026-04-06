from fastapi import FastAPI
from routes import chatbot, screening, appointments, mood, crisis, resources, forum, dashboard

app = FastAPI(title="MindfulSpace API")

# Include routers
app.include_router(chatbot.router)
app.include_router(screening.router)
app.include_router(appointments.router)
app.include_router(mood.router)
app.include_router(crisis.router)
app.include_router(resources.router)
app.include_router(forum.router)
app.include_router(dashboard.router)
