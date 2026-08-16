import asyncio
from typing import List, Optional
from models import Comment, CommentCreate, CommentUpdate

comments = []
counter = 1

async def get_comments() -> List[Comment]:
    await asyncio.sleep(0.2)
    return comments

async def get_comment(comment_id: int) -> Optional[Comment]:
    await asyncio.sleep(0.1)
    for comment in comments:
        if comment.id == comment_id:
            return comment
    return None


async def create_comment(comment: CommentCreate) -> Comment:
    global counter
    await asyncio.sleep(0.1)
    
    new_comment = Comment(
        id=counter,
        author=comment.author,
        text=comment.text
    )
    comments.append(new_comment)
    counter += 1
    return new_comment


async def update_comment(comment_id: int, comment: CommentUpdate) -> Optional[Comment]:
    await asyncio.sleep(0.1)
    
    for ids, existing_comment in enumerate(comments):
        if existing_comment.id == comment_id:
            updated_comment = Comment(
                id=comment_id,
                author=comment.author if comment.author is not None else existing_comment.author,
                text=comment.text if comment.text is not None else existing_comment.text
            )
            comments[ids] = updated_comment
            return updated_comment
    return None


async def delete_comment(comment_id: int) -> bool:
    await asyncio.sleep(0.1)
    
    for ids, comment in enumerate(comments):
        if comment.id == comment_id:
            comments.pop(ids)
            return True
    return False