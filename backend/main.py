# # # from fastapi import FastAPI, Depends,HTTPException,status
# # # from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# # # from sqlalchemy.orm import Session
# # # # from fastapi.middleware.cors import CORSMiddleware

# # # import schemas
# # # import auth
# # # import database
# # # import account

# # # app = FastAPI()


# # # def get_db():
# # #     db = database.SessionLocal()
# # #     try:
# # #         yield db

# # #     finally:
# # #         db.close()

# # # # app.add_middleware(
# # # #     CORSMiddleware,
# # # #     allow_origins=["*"],
# # # #     allow_credentials=True,
# # # #     allow_methods=["*"],
# # # #     allow_headers=["*"],
# # # # )

# # # @app.get("/")
# # # def home():
# # #     return {"message": "Medical Report Summarizer API is running"}

# # # # @app.post("/create/", response_model=schemas.Response)
# # # # def create(users: schemas.Users,db:Session=Depends(get_db)):
# # # #     return account.create_account(db,users)

# # # @app.get("/test/{item_id}")
# # # async def test(item_id: str,query: int = 1): # = 1 means it makes it optional
# # #     return {"hello": item_id}

# # # # @app.post("/login/")
# # # # def login(user: schemas.Users, db: Session = Depends(get_db)):
# # # #     return account.login_user(db, user)


# # # @app.post("/token",response_model=Token)
# # # async def login_for_access_token(form_data:OAuth2PasswordRequestForm = Depends()):
# # #     user = authenticate_user(db,form_data.username,form_data.password)
# # #     if not user:
# # #         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
# # #                             detail="Incorrect username or password",headers={"WWW-Authenticate":"Bearer"})
    
# # #     access_token_expires= timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
# # #     access_token = create_access_token(data={"sub":user.username},expires_delta=access_token_expires)
# # #     return {"access_token":access_token,"token_type":"bearer"}


# # # @app.get("/users/me",response_model=User)
# # # async def read_users_me(current_user: User = Depends(get_current_acitve_user)):
# # #     return current_user

# # # @app.get("/users/me/items")
# # # async def read_own_items(current_user:User = Depends(get_current_active_user)):
# # #     return ["item_id":1, "owner":current_user]


# # from fastapi import FastAPI, Depends, HTTPException, status
# # from fastapi.security import OAuth2PasswordRequestForm
# # from datetime import timedelta

# # import auth

# # app = FastAPI()


# # # ---------------- HOME ----------------
# # @app.get("/")
# # def home():
# #     return {"message": "Medical Report Summarizer API is running"}


# # # ---------------- LOGIN (TOKEN) ----------------
# # @app.post("/token", response_model=auth.Token)
# # def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):

# #     user = auth.authenticate_user(
# #         auth.fake_db,
# #         form_data.username,
# #         form_data.password
# #     )

# #     if not user:
# #         raise HTTPException(
# #             status_code=status.HTTP_401_UNAUTHORIZED,
# #             detail="Incorrect username or password",
# #             headers={"WWW-Authenticate": "Bearer"},
# #         )

# #     access_token_expires = timedelta(
# #         minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES
# #     )

# #     access_token = auth.create_access_token(
# #         data={"sub": user.username},
# #         expires_delta=access_token_expires
# #     )

# #     return {
# #         "access_token": access_token,
# #         "token_type": "bearer"
# #     }


# # # ---------------- CURRENT USER ----------------
# # @app.get("/users/me", response_model=auth.User)
# # def read_users_me(
# #     current_user: auth.User = Depends(auth.get_current_active_user)
# # ):
# #     return current_user


# # # ---------------- TEST ROUTE ----------------
# # @app.get("/users/me/items")
# # def read_own_items(
# #     current_user: auth.User = Depends(auth.get_current_active_user)
# # ):
# #     return {
# #         "items": [
# #             {"item_id": 1, "owner": current_user.username}
# #         ]
# #     }


# from fastapi import FastAPI, Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordRequestForm
# from datetime import timedelta

# import auth

# app = FastAPI()


# # ---------------- HOME ----------------
# @app.get("/")
# def home():
#     return {"message": "Medical Report Summarizer API is running"}


# # ---------------- LOGIN ----------------
# @app.post("/token", response_model=auth.Token)
# def login(form_data: OAuth2PasswordRequestForm = Depends()):

#     user = auth.authenticate_user(
#         form_data.username,
#         form_data.password
#     )

#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Incorrect username or password",
#             headers={"WWW-Authenticate": "Bearer"},
#         )

#     access_token = auth.create_access_token(
#         data={"sub": user.username},
#         expires_delta=timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
#     )

#     return {
#         "access_token": access_token,
#         "token_type": "bearer"
#     }


# # ---------------- PROTECTED ROUTE ----------------
# @app.get("/users/me", response_model=auth.User)
# def read_users_me(
#     current_user: auth.User = Depends(auth.get_current_active_user)
# ):
#     return current_user


# from fastapi import FastAPI, Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session
# from datetime import timedelta

# import auth
# import database
# import schemas
# import account

# app = FastAPI()


# # ---------------- DB ----------------
# def get_db():
#     db = database.SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# # ---------------- HOME ----------------
# @app.get("/")
# def home():
#     return {"message": "Medical Report Summarizer API is running"}


# # ---------------- REGISTER ----------------
# @app.post("/register")
# def register(user: schemas.Users, db: Session = Depends(get_db)):
#     return account.create_account(db, user)


# # ---------------- LOGIN ----------------
# @app.post("/token", response_model=schemas.Response)
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

#     user = account.login_user(db, schemas.Users(
#         username=form_data.username,
#         password=form_data.password
#     ))

#     token = auth.create_access_token(
#         data={"sub": user.username},
#         expires_delta=timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
#     )

#     return {
#         "id": user.id,
#         "username": user.username,
#         "access_token": token,
#         "token_type": "bearer"
#     }


# # ---------------- PROTECTED ROUTE ----------------
# @app.get("/users/me")
# def get_me(current_user=Depends(auth.get_current_user)):
#     return current_user

# from fastapi import FastAPI, Depends,HTTPException,Request
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session
# from datetime import timedelta

# import auth
# import database
# import schemas
# import account

# app = FastAPI()


# # ---------------- DB ----------------
# def get_db():
#     db = database.SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# # ---------------- HOME ----------------
# @app.get("/")
# def home():
#     return {"message": "Medical Report Summarizer API is running"}


# # ---------------- REGISTER ----------------
# @app.post("/register")
# def register(user: schemas.Users, db: Session = Depends(get_db)):
#     return account.create_account(db, user)


# # ---------------- LOGIN ----------------
# @app.post("/token")
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

#     user = account.login_user(db, schemas.Users(
#         username=form_data.username,
#         password=form_data.password
#     ))

#     token = auth.create_access_token(
#         data={"sub": user.username},
#         expires_delta=timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
#     )

#     return {
#         "message": "Login successful",
#         "id": user.id,
#         "username": user.username,
#         "access_token": token,
#         "token_type": "bearer"
#     }


# # ---------------- PROTECTED ----------------
# @app.get("/users/me")
# def get_me(current_user=Depends(auth.get_current_user)):
#     return current_user


# # ---------------- LOGOUT ----------------




# @app.post("/logout")
# def logout(request: Request):

#     auth_header = request.headers.get("Authorization")

#     print("AUTH HEADER:", auth_header)  # 👈 DEBUG

#     if not auth_header or not auth_header.startswith("Bearer "):
#         raise HTTPException(status_code=401, detail="Token missing or invalid")

#     token = auth_header.split(" ")[1]

#     auth.logout_user(token)

#     return {"message": "Logout successful"}

# import tempfile
# import os

# from fastapi import FastAPI, Depends, UploadFile, File
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session
# from datetime import timedelta
# from services.pipeline import process_report

# import auth
# import database
# import schemas
# import account

# from services.ocr_service import extract_text  # ✅ correct import

# app = FastAPI()

# # ---------------- DB ----------------
# def get_db():
#     db = database.SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# # ---------------- HOME ----------------
# @app.get("/")
# def home():
#     return {"message": "API running"}


# # ---------------- REGISTER ----------------
# @app.post("/register")
# def register(user: schemas.Users, db: Session = Depends(get_db)):
#     return account.create_account(db, user)


# # ---------------- LOGIN ----------------
# @app.post("/token", response_model=schemas.TokenResponse)
# def login(
#     form_data: OAuth2PasswordRequestForm = Depends(),
#     db: Session = Depends(get_db)
# ):

#     user = account.login_user(
#         db,
#         schemas.Users(
#             username=form_data.username,
#             password=form_data.password
#         )
#     )

#     token = auth.create_access_token(
#         data={"sub": user.username},
#         expires_delta=timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
#     )

#     return {
#         "message": "Login successful",
#         "id": user.id,
#         "username": user.username,
#         "access_token": token,
#         "token_type": "bearer"
#     }


# # ---------------- CURRENT USER ----------------
# @app.get("/users/me")
# def get_current_user(current_user=Depends(auth.get_current_user)):
#     return {
#         "message": "User fetched successfully",
#         "user": current_user
#     }


# # ---------------- LOGOUT ----------------
# @app.post("/logout")
# def logout(token: str = Depends(auth.oauth2_scheme)):
#     auth.logout_user(token)
#     return {"message": "Logout successful"}


# # ---------------- OCR UPLOAD (MAIN FEATURE) ----------------



# @app.post("/upload")
# async def upload_file(file: UploadFile = File(...)):

#     # Save file temporarily
#     with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
#         tmp.write(await file.read())
#         temp_path = tmp.name

#     try:
#         print("\n================ FILE UPLOADED ================\n")
#         print("Filename:", file.filename)
#         print("Temp Path:", temp_path)

#         # STEP 1: OCR
#         text = extract_text(temp_path)

#         print("\n================ OCR RAW OUTPUT ================\n")
#         print(text)

#         # STEP 2: PROCESS (CLEAN + EXTRACT + STRUCTURE)
#         result = process_report(text)

#         print("\n================ FINAL STRUCTURED OUTPUT ================\n")
#         print(result)

#         # STEP 3: RETURN RESPONSE
#         return {
#             "filename": file.filename,
#             "raw_text": text[:1000],
#             "structured_data": result
#         }

#     except Exception as e:
#         print("\n================ ERROR OCCURRED ================\n")
#         print(str(e))

#         return {"error": str(e)}

#     finally:
#         os.remove(temp_path)
#         print("\n================ TEMP FILE DELETED ================\n")


from sys import meta_path
import tempfile
import os

from fastapi import FastAPI, Depends, UploadFile, File, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from utils.text_cleaner import clean_text

from services.pipeline import process_report
from services.validator import validate_data   # ✅ NEW

import auth
import database
import schemas
import account

from services.ocr_service import extract_text

app = FastAPI()


# ---------------- DB ----------------
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- HOME ----------------
@app.get("/")
def home():
    return {"message": "API running"}


# ---------------- REGISTER ----------------
@app.post("/register")
def register(user: schemas.Users, db: Session = Depends(get_db)):
    return account.create_account(db, user)


# ---------------- LOGIN ----------------
@app.post("/token", response_model=schemas.TokenResponse)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = account.login_user(
        db,
        schemas.Users(
            username=form_data.username,
            password=form_data.password
        )
    )

    token = auth.create_access_token(
        data={"sub": user.username},
        expires_delta=timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    return {
        "message": "Login successful",
        "id": user.id,
        "username": user.username,
        "access_token": token,
        "token_type": "bearer"
    }


# ---------------- CURRENT USER ----------------
@app.get("/users/me")
def get_current_user(current_user=Depends(auth.get_current_user)):
    return {
        "message": "User fetched successfully",
        "user": current_user
    }


# ---------------- LOGOUT ----------------
@app.post("/logout")
def logout(token: str = Depends(auth.oauth2_scheme)):
    auth.logout_user(token)
    return {"message": "Logout successful"}


# ---------------- OCR + LLM PIPELINE ----------------
# @app.post("/upload")
# async def upload_file(file: UploadFile = File(...)):

#     if not file.filename:
#         raise HTTPException(status_code=400, detail="No file uploaded")

#     # Save temp file
#     with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
#         tmp.write(await file.read())
#         temp_path = tmp.name

#     try:
#         print("\n================ FILE UPLOADED ================\n")
#         print("Filename:", file.filename)

#         # ---------------- STEP 1: OCR ----------------
#         raw_text = extract_text(temp_path)

#         if not raw_text or len(raw_text.strip()) == 0:
#             raise HTTPException(status_code=400, detail="OCR failed or empty text")

#         # ---------------- STEP 2: CLEAN ----------------
#         cleaned_text = raw_text.replace("\n\n", "\n").strip()

#         # ---------------- STEP 3: LLM EXTRACTION ----------------
#         result = process_report(cleaned_text)

#         if result is None:
#             raise HTTPException(status_code=500, detail="LLM extraction failed")

#         # ---------------- STEP 4: VALIDATION ----------------
#         if not validate_data(result):
#             raise HTTPException(status_code=500, detail="Invalid structured data")

#         print("\n================ FINAL STRUCTURED OUTPUT ================\n")
#         print(result)

#         # ---------------- RESPONSE ----------------
#         return {
#             "status": "success",
#             "filename": file.filename,
#             "structured_data": result
#         }

#     except HTTPException as e:
#         raise e

#     except Exception as e:
#         print("\n================ ERROR OCCURRED ================\n")
#         print(str(e))

#         raise HTTPException(status_code=500, detail=str(e))

#     finally:
#         if os.path.exists(temp_path):
#             os.remove(temp_path)
#             print("\n================ TEMP FILE DELETED ================\n")
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")

    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
        tmp.write(await file.read())
        temp_path = tmp.name

    try:
        print("\n================ FILE UPLOADED ================\n")
        print("Filename:", file.filename)
        print("Temp Path:", temp_path)

        # ---------------- STEP 1: OCR ----------------
        print("\n[STEP 1] Running OCR...")
        raw_text = extract_text(temp_path)

        print("\n[STEP 1 OUTPUT]\n", raw_text[:500] if raw_text else "None")

        if not raw_text or len(raw_text.strip()) == 0:
            raise HTTPException(status_code=400, detail="OCR failed or empty text")

        # ---------------- STEP 2: CLEAN ----------------
        print("\n[STEP 2] Cleaning text...")
        cleaned_text = clean_text(raw_text)

        # ---------------- STEP 3: LLM EXTRACTION ----------------
        print("\n[STEP 3] Calling LLM...")
        result = process_report(cleaned_text)

        print("\n[STEP 3 OUTPUT]\n", result)

        if result is None:
            raise HTTPException(status_code=500, detail="LLM extraction failed")

        # ---------------- STEP 4: VALIDATION ----------------
        print("\n[STEP 4] Validating data...")
        if not validate_data(result):
            raise HTTPException(status_code=500, detail="Invalid structured data")

        print("\n================ FINAL STRUCTURED OUTPUT ================\n")
        print(result)

        # ---------------- RESPONSE ----------------
        return {
            "status": "success",
            "filename": file.filename,
            "structured_data": result
        }

    except HTTPException as e:
        raise e

    except Exception as e:
        import traceback
        print("\n================ FULL ERROR TRACE ================\n")
        traceback.print_exc()   # 🔥 THIS WILL SHOW REAL ERROR
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        # ⚠️ Keep file during debugging (comment this if needed)
        if os.path.exists(temp_path):
            os.remove(temp_path)
            print("\n================ TEMP FILE DELETED ================\n")


