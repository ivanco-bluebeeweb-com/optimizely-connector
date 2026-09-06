"""Pydantic schemas for Optimizely Connector."""
from __future__ import annotations
from typing import Any, Optional, List, Dict
from pydantic import BaseModel, Field

class NoParams(BaseModel):
    """Empty parameters model."""
    pass

class ConnectParams(BaseModel):
    label: str = Field(default="", description="Friendly connection label, e.g. Primary Optimizely.")
    personal_token: str = Field(description="Optimizely Personal Access Token.")
    base_url: str = Field(default="https://api.optimizely.com/v2", description="Optimizely API base URL.")

class ConnectionIdParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier (empty uses active connection).")

class ConnectionRecord(BaseModel):
    id: str
    label: str
    masked_key: str
    base_url: str
    is_active: bool

class ConnectionList(BaseModel):
    connections: list[ConnectionRecord]
    total: int

class DeleteResult(BaseModel):
    success: bool
    message: str

class FeatureRecord(BaseModel):
    id: str
    name: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[str] = None
    raw: Dict[str, Any] = Field(default_factory=dict)

class FeatureList(BaseModel):
    features: list[FeatureRecord]
    total: int

class ListFeatureParams(BaseModel):
    connection_id: str = Field(default="", description="Optional connection ID.")
    limit: int = Field(default=20, ge=1, le=100, description="Max records to return.")

class GetFeatureParams(BaseModel):
    connection_id: str = Field(default="", description="Optional connection ID.")
    feature_id: str = Field(description="Optimizely Feature ID.")

class AuditHealthReport(BaseModel):
    healthy: bool
    total_features: int
    details: Dict[str, Any] = Field(default_factory=dict)
    summary: str
