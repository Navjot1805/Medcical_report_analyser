# from sqlalchemy.orm import Session
# import models
# import schemas
# from fastapi import HTTPException


# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     return plain_password == hashed_password


# def create_account(db: Session, user: schemas.Users):
#         # check if username already exists
#     existing_user = db.query(models.Users).filter(
#         models.Users.username == user.username
#     ).first()

#     if existing_user:
#         raise HTTPException(
#             status_code=400,
#             detail="Username already exists"
#         )

#     new_user = models.Users(
#         username=user.username,
#         password=user.password
#     )

#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)

#     return new_user   # ✅ THIS IS IMPORTANT



# def login_user(db, user):

#     db_user = db.query(models.Users).filter(
#         models.Users.username == user.username
#     ).first()

#     if not db_user:
#         raise HTTPException(status_code=404, detail="User not found")

#     if not verify_password(user.password, db_user.password):
#         raise HTTPException(status_code=401, detail="Invalid password")

#     return {
#         "message": "Login successful",
#         "user_id": db_user.id,
#         "username": db_user.username
#     }



# from sqlalchemy.orm import Session
# import models
# import schemas
# import auth
# from fastapi import HTTPException


# def create_account(db: Session, user: schemas.Users):

#     existing_user = db.query(models.Users).filter(
#         models.Users.username == user.username
#     ).first()

#     if existing_user:
#         raise HTTPException(status_code=400, detail="Username already exists")

#     new_user = models.Users(
#         username=user.username,
#         password=auth.hash_password(user.password)  # ✅ HASHED
#     )

#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)

#     return new_user


# def login_user(db: Session, user: schemas.Users):

#     db_user = db.query(models.Users).filter(
#         models.Users.username == user.username
#     ).first()

#     if not db_user:
#         raise HTTPException(status_code=404, detail="User not found")

#     if not auth.verify_password(user.password, db_user.password):
#         raise HTTPException(status_code=401, detail="Invalid password")

#     return db_user


# from sqlalchemy.orm import Session
# import models
# import schemas
# import auth
# from fastapi import HTTPException


# def create_account(db: Session, user: schemas.Users):

#     existing_user = db.query(models.Users).filter(
#         models.Users.username == user.username
#     ).first()

#     if existing_user:
#         raise HTTPException(status_code=400, detail="Username already exists")

#     new_user = models.Users(
#         username=user.username,
#         password=auth.hash_password(user.password)
#     )

#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)

#     return new_user


# def login_user(db: Session, user: schemas.Users):

#     db_user = db.query(models.Users).filter(
#         models.Users.username == user.username
#     ).first()

#     if not db_user:
#         raise HTTPException(status_code=404, detail="User not found")

#     if not auth.verify_password(user.password, db_user.password):
#         raise HTTPException(status_code=401, detail="Invalid password")

#     return db_user


from sqlalchemy.orm import Session
import models
import schemas
import auth
from fastapi import HTTPException


def create_account(db: Session, user: schemas.Users):

    existing_user = db.query(models.Users).filter(
        models.Users.username == user.username
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")

    new_user = models.Users(
        username=user.username,
        password=auth.hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(db: Session, user: schemas.Users):

    db_user = db.query(models.Users).filter(
        models.Users.username == user.username
    ).first()

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    if not auth.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid password")

    return db_user