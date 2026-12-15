from sqlalchemy import select

from database import Base, SessionLocal, engine
from models import Post

# 1. Create tables (reads Base's register → runs CREATE TABLE posts ...)
Base.metadata.create_all(bind=engine)

# 2. Open a session (one "phone call")
db = SessionLocal()

# 3. CREATE: make a Python object. Nothing is in the DB yet!
new_post = Post(title="Abhinav the fastapi expert", content="Hello from SQLAlchemy!", author="Abhinav")
print("Before commit, id =", new_post.id)   # None: the DB hasn't assigned one yet

db.add(new_post)      # "stage" it (like git add)
db.commit()           # actually write to disk (like git commit)
db.refresh(new_post)  # reload from the DB to get the generated id and date
print("After commit, id =", new_post.id, "| date:", new_post.date_posted)

# 4. UPDATE: change a Python attribute, then commit
post = db.get(Post, 1)
post.title = "My first DB post (edited)"
db.commit()
print("Updated:", db.get(Post, 1).title)

# 5. DELETE: stage the delete, then commit
db.delete(new_post)
db.commit()          # ← the line you were missing

# 6. READ ALL: the post we just created should NOT be in this list
print("--- All posts ---")
for post in db.scalars(select(Post)).all():
    print(post.id, post.title, "by", post.author)

# 7. Hang up
db.close()