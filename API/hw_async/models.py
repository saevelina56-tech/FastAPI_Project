from pydantic import BaseModel
from typing import Optional

class Comment(BaseModel):
    id: int
    author: str
    text: str

class CommentCreate(BaseModel):
    author: str
    text: str


class CommentUpdate(BaseModel):
    author: Optional[str] = None
    text: Optional[str] = None