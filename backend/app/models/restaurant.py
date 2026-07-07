"""
SQLAlchemy ORM models for Lunch Roulette.

These models act as the application's canonical data shape. Provider
implementations map their raw API responses into these structures so the
rest of the application stays provider-agnostic.
"""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Restaurant(Base):
    __tablename__ = "restaurants"

    id: Mapped[str] = mapped_column(String(128), primary_key=True)
    """Composite key: '{provider}:{provider_id}', e.g. 'naver:12345678'"""

    provider: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    provider_id: Mapped[str] = mapped_column(String(128), nullable=False)

    name: Mapped[str] = mapped_column(String(256), nullable=False)
    cuisine: Mapped[str | None] = mapped_column(String(64))
    address: Mapped[str | None] = mapped_column(String(512))
    phone: Mapped[str | None] = mapped_column(String(32))
    website: Mapped[str | None] = mapped_column(String(512))

    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)

    rating: Mapped[float | None] = mapped_column(Float)
    review_count: Mapped[int] = mapped_column(Integer, default=0)

    # Price tier: 1=$ 2=$$ 3=$$$
    price_tier: Mapped[int | None] = mapped_column(Integer)

    # Comma-separated photo URLs (simple; use a join table later if needed)
    photo_urls: Mapped[str | None] = mapped_column(Text)

    is_open: Mapped[bool | None] = mapped_column(Boolean)
    opening_hours: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    reviews: Mapped[list["Review"]] = relationship("Review", back_populates="restaurant", cascade="all, delete-orphan")
    ai_cache: Mapped["AICache | None"] = relationship("AICache", back_populates="restaurant", uselist=False)


class Review(Base):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    restaurant_id: Mapped[str] = mapped_column(String(128), ForeignKey("restaurants.id"), nullable=False, index=True)

    provider: Mapped[str] = mapped_column(String(32), nullable=False)
    provider_review_id: Mapped[str | None] = mapped_column(String(128))

    author: Mapped[str | None] = mapped_column(String(128))
    text: Mapped[str | None] = mapped_column(Text)
    rating: Mapped[float | None] = mapped_column(Float)
    created_at: Mapped[datetime | None] = mapped_column(DateTime)

    restaurant: Mapped["Restaurant"] = relationship("Restaurant", back_populates="reviews")


class AICache(Base):
    """Stores cached AI-generated review summaries. Never regenerate if a row exists."""

    __tablename__ = "ai_cache"

    restaurant_id: Mapped[str] = mapped_column(String(128), ForeignKey("restaurants.id"), primary_key=True)

    summary: Mapped[str | None] = mapped_column(Text)
    positives: Mapped[str | None] = mapped_column(Text)  # JSON array stored as string
    negatives: Mapped[str | None] = mapped_column(Text)  # JSON array stored as string
    cuisine_tags: Mapped[str | None] = mapped_column(Text)  # JSON array stored as string
    confidence: Mapped[float | None] = mapped_column(Float)

    generated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    restaurant: Mapped["Restaurant"] = relationship("Restaurant", back_populates="ai_cache")
