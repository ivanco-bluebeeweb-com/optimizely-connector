"""Resource handlers for Optimizely Connector."""
from __future__ import annotations
from typing import Any
from imperal_sdk import ActionResult
from app import chat
from schemas import (
    ListFeatureParams, GetFeatureParams,
    FeatureRecord, FeatureList, AuditHealthReport, ConnectionIdParams
)
from handlers_connection import resolve_client

@chat.function("list_features", "List features in Optimizely.", action_type="read", chain_callable=True, event="optimizely-connector.list_features", effects=["read:features"], data_model=FeatureList)
async def list_features(params: ListFeatureParams, ctx) -> ActionResult:
    client = await resolve_client(ctx, params.connection_id)
    try:
        raw_items = await client.list_features(limit=params.limit)
        items = []
        for r in raw_items:
            rid = str(r.get("id") or r.get("key") or r.get("uuid") or "unknown")
            rname = r.get("name") or r.get("title") or r.get("label") or rid
            items.append({"id": rid, "name": rname, "status": r.get("status"), "created_at": r.get("createdAt") or r.get("created_at"), "raw": r})
        return ActionResult.success({"features": items, "total": len(items)}, summary=f"Found {len(items)} features.")
    except Exception as e:
        return ActionResult.error(f"Error listing features: {e}")

@chat.function("get_feature", "Get details of one Feature in Optimizely.", action_type="read", chain_callable=True, event="optimizely-connector.get_feature", effects=["read:feature"], data_model=FeatureRecord)
async def get_feature(params: GetFeatureParams, ctx) -> ActionResult:
    client = await resolve_client(ctx, params.connection_id)
    try:
        r = await client.get_feature(params.feature_id)
        rid = str(r.get("id") or params.feature_id)
        rname = r.get("name") or r.get("title") or rid
        return ActionResult.success({"id": rid, "name": rname, "status": r.get("status"), "created_at": r.get("createdAt") or r.get("created_at"), "raw": r}, summary=f"Retrieved Feature {rid}.")
    except Exception as e:
        return ActionResult.error(f"Error retrieving Feature: {e}")

@chat.function("audit_feature_health", "Audit health of Optimizely features and connectivity.", action_type="read", chain_callable=True, event="optimizely-connector.audit_feature_health", effects=["read:audit"], data_model=AuditHealthReport)
async def audit_feature_health(params: ConnectionIdParams, ctx) -> ActionResult:
    client = await resolve_client(ctx, params.connection_id)
    try:
        items = await client.list_features(limit=50)
        return ActionResult.success({
            "healthy": True,
            "total_features": len(items),
            "details": {"sample_count": len(items)},
            "summary": f"Optimizely healthy. Sampled {len(items)} features."
        }, summary=f"Optimizely health check passed with {len(items)} features.")
    except Exception as e:
        return ActionResult.error(f"Error auditing Optimizely health: {e}")
