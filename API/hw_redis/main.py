from fastapi import FastAPI, HTTPException, status, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional
import asyncio
import redis
import json
from fastapi import BackgroundTasks, FastAPI, HTTPException

from redis_client import get_cache, set_cache, delete_cache, clear_all_cache
from workers import send_notification

class ArticleBase(BaseModel):
    title: str
    content: str

class Article(ArticleBase):
    id: int

class ArticleCreate(ArticleBase):
    pass

    
articles = []
counter = 1

app = FastAPI()

CACHE_KEY = "articles:all"
CACHE_KEY_ID = "article:"
CACHE_TTL_SECONDS = 60

@app.get("/articles", response_model=List[Article])
async def get_articles():
    cached_data = get_cache(CACHE_KEY)
    
    if cached_data is not None:
        print("Данные получены из кеша Redis")
        return cached_data
    
    print("Данные получены из базы")
    
    set_cache(CACHE_KEY, articles, ttl=CACHE_TTL_SECONDS)
    
    return articles


@app.get("/articles/{article_id}", response_model=Article)
async def get_article(article_id: int):
    cache_key = f"{CACHE_KEY_ID}{article_id}"
    
    cached_data = get_cache(cache_key)
    
    if cached_data is not None:
        print(f"Статья {article_id} получена из кеша Redis")
        return cached_data
    
    article = None
    for a in articles:
        if a.id == article_id:
            article = a
            break
    
    if article is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Статья с ID {article_id} не найдена"
        )
    
    print(f"Статья {article_id} получена из базы (списка)")
    set_cache(cache_key, article.dict(), ttl=CACHE_TTL_SECONDS)
    
    return article

@app.post("/articles", response_model=Article, status_code=status.HTTP_201_CREATED)
async def create_article(article: ArticleCreate, background_tasks: BackgroundTasks):
    global counter

    new_article = Article(
        id=counter,
        title=article.title,
        content=article.content
    )
    articles.append(new_article)
    counter += 1
    delete_cache(CACHE_KEY)
    background_tasks.add_task(send_notification, new_article.id)
    return new_article

@app.delete("/cache")
async def clear_cache():
    clear_all_cache()