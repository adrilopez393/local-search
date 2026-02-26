from sqlalchemy import (
    Column, String, Boolean, Text, Integer, SmallInteger,
    Date, DateTime, ForeignKey, UniqueConstraint, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


class Client(Base):
    __tablename__ = "clients"

    id         = Column(UUID(as_uuid=True), primary_key=True, server_default=func.gen_random_uuid())
    name       = Column(String(255), nullable=False)
    email      = Column(String(255))
    notes      = Column(Text)
    is_active  = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())

    projects = relationship("Project", back_populates="client", cascade="all, delete-orphan")


class Project(Base):
    __tablename__ = "projects"

    id                  = Column(UUID(as_uuid=True), primary_key=True, server_default=func.gen_random_uuid())
    client_id           = Column(UUID(as_uuid=True), ForeignKey("clients.id", ondelete="CASCADE"), nullable=False)
    name                = Column(String(255), nullable=False)
    gbp_account_id      = Column(String(255))            # "accounts/{id}" — BUSINESS_GROUP del cliente
    gbp_account_type    = Column(String(50), default="BUSINESS_GROUP")
    is_active           = Column(Boolean, default=True)
    created_at          = Column(DateTime(timezone=True), server_default=func.now())
    updated_at          = Column(DateTime(timezone=True), server_default=func.now())

    client    = relationship("Client", back_populates="projects")
    locations = relationship("Location", back_populates="project", cascade="all, delete-orphan")


class Location(Base):
    __tablename__ = "locations"

    id                    = Column(UUID(as_uuid=True), primary_key=True, server_default=func.gen_random_uuid())
    project_id            = Column(UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    gbp_location_id       = Column(String(255), nullable=False)
    name                  = Column(String(255))
    address               = Column(Text)
    phone                 = Column(String(50))
    website               = Column(String(500))
    primary_category      = Column(String(255))
    additional_categories = Column(JSON, default=list)
    is_verified           = Column(Boolean, default=False)
    is_suspended          = Column(Boolean, default=False)
    is_active             = Column(Boolean, default=True)
    last_synced_at        = Column(DateTime(timezone=True))
    created_at            = Column(DateTime(timezone=True), server_default=func.now())
    updated_at            = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (UniqueConstraint("project_id", "gbp_location_id"),)

    project = relationship("Project", back_populates="locations")
    metrics = relationship("MetricDaily", back_populates="location", cascade="all, delete-orphan")
    reviews = relationship("Review", back_populates="location", cascade="all, delete-orphan")


class MetricDaily(Base):
    __tablename__ = "metrics_daily"

    id                         = Column(UUID(as_uuid=True), primary_key=True, server_default=func.gen_random_uuid())
    location_id                = Column(UUID(as_uuid=True), ForeignKey("locations.id", ondelete="CASCADE"), nullable=False)
    date                       = Column(Date, nullable=False)
    impressions_desktop_maps   = Column(Integer, default=0)
    impressions_desktop_search = Column(Integer, default=0)
    impressions_mobile_maps    = Column(Integer, default=0)
    impressions_mobile_search  = Column(Integer, default=0)
    website_clicks             = Column(Integer, default=0)
    call_clicks                = Column(Integer, default=0)
    direction_requests         = Column(Integer, default=0)
    created_at                 = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (UniqueConstraint("location_id", "date"),)

    location = relationship("Location", back_populates="metrics")


class Review(Base):
    __tablename__ = "reviews"

    id               = Column(UUID(as_uuid=True), primary_key=True, server_default=func.gen_random_uuid())
    location_id      = Column(UUID(as_uuid=True), ForeignKey("locations.id", ondelete="CASCADE"), nullable=False)
    gbp_review_id    = Column(String(255), nullable=False)
    author_name      = Column(String(255))
    rating           = Column(SmallInteger)
    comment          = Column(Text)
    reply            = Column(Text)
    reply_updated_at = Column(DateTime(timezone=True))
    review_date      = Column(DateTime(timezone=True))
    created_at       = Column(DateTime(timezone=True), server_default=func.now())
    updated_at       = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (UniqueConstraint("location_id", "gbp_review_id"),)

    location = relationship("Location", back_populates="reviews")
