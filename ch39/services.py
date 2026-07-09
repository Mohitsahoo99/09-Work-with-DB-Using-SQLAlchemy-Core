from db import engine
from tables import users,posts
from sqlalchemy import insert, select, asc, desc, func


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


## Get all users orderd by name (A-Z)
def get_users_orderd_by_name():
    with engine.connect() as conn:  
        stmt = select(users).order_by(asc(users.c.name))
        result =conn.execute(stmt).fetchall()
        return result


## Get all Posts orderd by latest
def get_Post_latest_first():
    with engine.connect() as conn:  
        stmt = select(posts).order_by(desc(posts.c.id))
        result =conn.execute(stmt).fetchall()
        return result



###  Group Post by user (Count how many posts each user has)
def get_post_count_per_user():
    with engine.connect() as conn:  
        stmt = select(
            posts.c.user_id,
            func.count(posts.c.id).label("total posts")
        ).group_by (posts.c.user_id)
        result =conn.execute(stmt).fetchall()
        return result
    

## Join User and Posts (List all post with author names)
def get_posts_with_author():
    with engine.connect() as conn:  
        stmt = select(
            posts.c.id,
            posts.c.title,
            users.c.name.label("author_name")
        ).join(users, posts.c.user_id == users.c.id)
        result = conn.execute(stmt).fetchall()
        return result
