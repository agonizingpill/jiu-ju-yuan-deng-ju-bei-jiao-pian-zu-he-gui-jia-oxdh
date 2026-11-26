from sqlalchemy import Boolean, CheckConstraint, Column, DateTime, Float, ForeignKey, Integer, JSON, String, Table

from core.db import metadata


blind_tests = Table('blind_tests', metadata,
    Column('code', String(64), primary_key=True),
    Column('reels', JSON, nullable=False),
    Column('error_limit', Float, nullable=False),
    Column('training', JSON, nullable=False),
    Column('baseline', JSON, nullable=False),
    Column('samples', JSON, nullable=True),
    Column('token', String(64), nullable=True, unique=True),
    Column('verdict', JSON, nullable=True),
    Column('status', String(16), nullable=False),
    Column('created_at', DateTime, nullable=False),
)
