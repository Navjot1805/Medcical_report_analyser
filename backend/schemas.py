# from pydantic import BaseModel, Field, field_validator
# from typing import Annotated


# class Users(BaseModel):
#     username: Annotated[str,Field(...,description="enter name")]
#     password: str = Field(min_length=8, max_length=50)


#     @field_validator("password")
#     def numeric_password_only(cls, v):
#         if not v.isdigit():
#             raise ValueError("Password must contain only numbers (0-9)")
#         return v



# class Response(Users):
#     id: int


# class Config:
#     from_attributes = True  # (Pydantic v2) replaces old 'orm_mode = True'
# # It allows your Pydantic schema to read data directly from SQLAlchemy models (ORM objects).


# #Models (SQLAlchemy)
# # Represent database tables
# # Define how data is stored in DB
# # Used for DB operations (CRUD)

# # Schemas (Pydantic)
# # Represent API request & response structure
# # Validate incoming data
# # Control what data is sent/returned


# from pydantic import BaseModel, Field, field_validator


# class Users(BaseModel):
#     username: str
#     password: str = Field(min_length=8, max_length=50)

#     @field_validator("password")
#     def numeric_password_only(cls, v):
#         if not v.isdigit():
#             raise ValueError("Password must contain only numbers")
#         return v


# class Response(BaseModel):
#     id: int
#     username: str

#     class Config:
#         from_attributes = True


# from pydantic import BaseModel, Field, field_validator


# class Users(BaseModel):
#     username: str
#     password: str = Field(min_length=8, max_length=50)

#     @field_validator("password")
#     def validate_password(cls, v):
#         if len(v) < 8:
#             raise ValueError("Password must be at least 8 characters")
#         return v


# class TokenResponse(BaseModel):
#     id: int
#     username: str
#     access_token: str
#     token_type: str

from pydantic import BaseModel, Field, field_validator


class Users(BaseModel):
    username: str
    password: str = Field(min_length=8, max_length=50)

    @field_validator("password")
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v


class TokenResponse(BaseModel):
    message: str
    id: int
    username: str
    access_token: str
    token_type: str