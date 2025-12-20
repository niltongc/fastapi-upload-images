from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse
from app.db import Post, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

text_posts = {
    1: {"title": "New Post", "content": "cool test post"},
    2: {"title": "Daily Update", "content": "just sharing a quick thought"},
    3: {"title": "Random Idea", "content": "this popped into my head today"},
    4: {"title": "Tech Talk", "content": "learning something new every day"},
    5: {"title": "Quick Note", "content": "writing this before I forget"},
    6: {"title": "Small Win", "content": "today was more productive than expected"},
    7: {"title": "Late Night Post", "content": "thinking about future projects"},
    8: {"title": "Morning Thoughts", "content": "coffee makes everything better"},
    9: {"title": "Mini Update", "content": "still testing some features"},
    10: {"title": "Another Post", "content": "just another random test post"}
}

                   
@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post(id: int) -> PostResponse:
    if id not in text_posts:
        raise HTTPException(404, "Post not found")
    return text_posts.get(id)

@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content}
    text_posts[max(text_posts.keys()) + 1] = new_post
    return new_post