from fastapi import FastAPI, HTTPException, status
from typing import List
from models import Comment, CommentCreate, CommentUpdate
from crud import get_comments, get_comment, create_comment, update_comment, delete_comment

app = FastAPI(title="Comments API")

@app.get("/comments", response_model=List[Comment])
async def get_all_comments():
    return await get_comments()

@app.get("/comments/{comment_id}", response_model=Comment)
async def get_comment_by_id(comment_id: int):
    comment = await get_comment(comment_id)
    if comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )
    return comment

@app.post("/comments", response_model=Comment, status_code=status.HTTP_201_CREATED)
async def create_new_comment(comment: CommentCreate):
    return await create_comment(comment)

@app.put("/comments/{comment_id}", response_model=Comment)
async def update_existing_comment(comment_id: int, comment: CommentUpdate):
    updated_comment = await update_comment(comment_id, comment)
    if updated_comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )
    return updated_comment

@app.delete("/comments/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_comment(comment_id: int):
    deleted = await delete_comment(comment_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )
    return None