from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import ForumPost
from database import get_db
from models_db import ForumDB

router = APIRouter(prefix="/forum", tags=["Forum"])

@router.post("/post")
def create_post(post: ForumPost, db: Session = Depends(get_db)):
    forum_post = ForumDB(**post.dict())
    db.add(forum_post)
    db.commit()
    db.refresh(forum_post)
    return {"id": forum_post.id, "content": forum_post.content}
