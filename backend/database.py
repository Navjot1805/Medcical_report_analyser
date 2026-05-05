# # from sqlalchemy import create_engine
# # from sqlalchemy.orm import sessionmaker, declarative_base
# # from sqlalchemy import text
# # import os
# # from dotenv import load_dotenv

# # load_dotenv()  # load environment variables from .env file

# # DATABASE_URL = os.getenv("DATABASE_URL")  # get DB connection string

# # engine = create_engine(DATABASE_URL)  # create DB engine

# # # create DB session factory
# # SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
# # # autoflush → “Send changes before query?”
# # # autocommit → “Save changes permanently automatically?”

# # Base = declarative_base()  # base class for models


# # # DB connection test (runs only if this file is executed directly)
# # if __name__ == "__main__":
# #     try:
# #         with engine.connect() as conn:
# #             conn.execute(text("SELECT 1"))  # simple test query
# #         print("✅ MySQL connected successfully")
# #     except Exception as e:
# #         print("❌ MySQL connection failed:", e)


# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base
# import os
# from dotenv import load_dotenv

# load_dotenv()

# DATABASE_URL = os.getenv("DATABASE_URL")

# engine = create_engine(DATABASE_URL, future=True)

# SessionLocal = sessionmaker(
#     bind=engine,
#     autoflush=False,
#     autocommit=False,
#     future=True
# )

# Base = declarative_base()


# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base
# import os
# from dotenv import load_dotenv

# load_dotenv()

# DATABASE_URL = os.getenv("DATABASE_URL")

# engine = create_engine(DATABASE_URL)

# SessionLocal = sessionmaker(
#     bind=engine,
#     autoflush=False,
#     autocommit=False
# )

# Base = declarative_base()

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()