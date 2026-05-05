# from database import Base
# from sqlalchemy import Column, Integer, String

# class Users(Base):
#     __tablename__ = 'users_detail'

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String, unique=True)
#     password = Column(String)

# from database import Base
# from sqlalchemy import Column, Integer, String

# class Users(Base):
#     __tablename__ = "users_detail"

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String(50), unique=True, index=True)
#     password = Column(String(255))


from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func


# ---------------- USERS ----------------
class Users(Base):
    __tablename__ = "users_detail"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    password = Column(String(255))

    # 🔗 Relationship: one user → many reports
    reports = relationship("Report", back_populates="user")


# ---------------- REPORTS ----------------
class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users_detail.id"))
    file_name = Column(String(255))
    created_at = Column(TIMESTAMP, server_default=func.now())

    # 🔗 Relationships
    user = relationship("Users", back_populates="reports")
    tests = relationship("TestResult", back_populates="report")


# ---------------- TESTS ----------------
class TestResult(Base):
    __tablename__ = "tests"

    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("reports.id"))

    test_name = Column(String(255))
    value = Column(String(50))
    unit = Column(String(50))
    reference_range = Column(String(100))
    status = Column(String(20))

    # 🔗 Relationship
    report = relationship("Report", back_populates="tests")