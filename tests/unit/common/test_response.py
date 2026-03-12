"""Unit tests for the unified response contract."""

from __future__ import annotations

from app.common.response import ApiResponse, ResponseMeta


def test_api_response_model_dump_contains_standard_fields() -> None:
    payload = ApiResponse(
        code="OK",
        message="ok",
        data={"status": "up"},
        meta=ResponseMeta(request_id="req-1", trace_id="trace-1", module="system.health"),
    )

    dumped = payload.model_dump(mode="json")

    assert dumped["code"] == "OK"
    assert dumped["data"]["status"] == "up"
    assert dumped["meta"]["request_id"] == "req-1"
    assert dumped["meta"]["trace_id"] == "trace-1"
