from datetime import datetime

from sqlalchemy import (
    String, Integer, Text, DateTime, ForeignKey, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Repository(Base):

    __tablename__ = "repositories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    owner: Mapped[str] = mapped_column(String(100))
    name: Mapped[str] = mapped_column(String(100))

    full_name: Mapped[str] = mapped_column(
        String(200), unique=True, index=True
    )

    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    language: Mapped[str | None] = mapped_column(String(50), nullable=True)

    stars: Mapped[int] = mapped_column(Integer, default=0)
    forks: Mapped[int] = mapped_column(Integer, default=0)

    html_url: Mapped[str] = mapped_column(String(500))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    reviews: Mapped[list["Review"]] = relationship(
        back_populates="repository",
        cascade="all, delete-orphan"
    )


class Review(Base):

    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    repository_id: Mapped[int] = mapped_column(
        ForeignKey("repositories.id")
    )

    pull_number: Mapped[int] = mapped_column(Integer)

    summary: Mapped[str] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    repository: Mapped["Repository"] = relationship(
        back_populates="reviews"
    )

    findings: Mapped[list["Finding"]] = relationship(
        back_populates="review",
        cascade="all, delete-orphan"
    )


class Finding(Base):

    __tablename__ = "findings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    review_id: Mapped[int] = mapped_column(
        ForeignKey("reviews.id")
    )

    severity: Mapped[str] = mapped_column(String(20))
    category: Mapped[str] = mapped_column(String(30))

    file: Mapped[str] = mapped_column(String(500))
    line: Mapped[int | None] = mapped_column(Integer, nullable=True)

    issue: Mapped[str] = mapped_column(Text)
    explanation: Mapped[str] = mapped_column(Text)
    suggested_fix: Mapped[str] = mapped_column(Text)

    review: Mapped["Review"] = relationship(
        back_populates="findings"
    )