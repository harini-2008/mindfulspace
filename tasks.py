# tasks.py
from celery import Celery

app = Celery("tasks", broker="redis://localhost:6379/0")

@app.task
def post_crisis_followup(user_id, hours):
    # Send notification or schedule counselor check-in
    print(f"Follow-up for user {user_id} after {hours} hours")
