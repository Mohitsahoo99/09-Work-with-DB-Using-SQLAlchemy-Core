## CRUD
from db import engine
from tables import users,posts
from sqlalchemy import insert, select, update, delete


### Insert or Create User
def create_user(name: str, email: str):
    with engine.connect() as conn:   ### context manager
        stmt =insert(users).values(name=name, email=email)
        conn.execute(stmt)
        conn.commit()



### Insert or Create Post
def create_post(user_id: int, title: str, content: str):
    with engine.connect() as conn:   ### context manager
        stmt =insert(posts).values(user_id=user_id, title=title, content=content)
        conn.execute(stmt)
        conn.commit()


## Get singal user by ID
def get_user_by_id(user_id: int):
    with engine.connect() as conn:   ### context manager
        stmt = select(users).where(users.c.id == user_id)
        result = conn.execute(stmt).first() ### first use for singal data
        return result




## Get All users
def get_all_users():
    with engine.connect() as conn:   ### context manager
        stmt = select(users)
        result = conn.execute(stmt).fetchall() ### fetchall for all data
        return result


## Get Post by User
def get_post_by_users(user_id: int):
    with engine.connect() as conn:   ### context manager
        stmt = select(posts).where(posts.c.user_id == user_id)
        result = conn.execute(stmt).fetchall() ### fetchall for all data
        return result


## Update User Email
def update_user_email(user_id: int, new_email: str):
    with engine.connect() as conn:   ### context manager
        stmt = update(users).where(users.c.id == user_id).values(email=new_email)
        result = conn.execute(stmt)
        conn.commit()



### Delete Post
def delete_post(post_id: int):
    with engine.connect() as conn:   ### context manager
        stmt = delete(posts).where(posts.c.id == post_id)
        result = conn.execute(stmt)
        conn.commit()
