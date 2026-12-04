import uuid
from typing import Any, Dict, Optional
from playwright.sync_api import APIRequestContext, APIResponse


class ApiClient:
    """Helper de API com isolamento de sessao via X-Session-Id unico por instancia."""

    def __init__(self, request: APIRequestContext, session_id: Optional[str] = None):
        self.request = request
        self.session_id = session_id or f"qa-test-{uuid.uuid4().hex[:12]}"

    def _headers(self, extra: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        headers = {
            "X-Session-Id": self.session_id,
            "Content-Type": "application/json",
        }
        if extra:
            headers.update(extra)
        return headers

    def login(self, email: str, password: str) -> APIResponse:
        return self.request.post(
            "/api/login",
            data={"email": email, "password": password},
            headers={"Content-Type": "application/json"},
        )

    def get_vehicles(self, page: Optional[int] = None, limit: Optional[int] = None) -> APIResponse:
        params: Dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if limit is not None:
            params["limit"] = limit
        return self.request.get("/api/vehicles", params=params)

    def get_vehicle(self, vehicle_id: int) -> APIResponse:
        return self.request.get(f"/api/vehicles/{vehicle_id}")

    def get_vehicle_specs(self, vehicle_id: int) -> APIResponse:
        return self.request.get(f"/api/vehicles/{vehicle_id}/specs")

    def get_favorites(self) -> APIResponse:
        return self.request.get("/api/favorites", headers=self._headers())

    def add_favorite(self, vehicle_id: int) -> APIResponse:
        return self.request.post(
            "/api/favorites",
            data={"vehicleId": vehicle_id},
            headers=self._headers(),
        )

    def remove_favorite(self, vehicle_id: int) -> APIResponse:
        return self.request.delete(
            f"/api/favorites/{vehicle_id}",
            headers=self._headers(),
        )

    def get_revisions(self, vehicle_id: int) -> APIResponse:
        return self.request.get(
            f"/api/vehicles/{vehicle_id}/revisions",
            headers=self._headers(),
        )

    def create_revision(self, vehicle_id: int, payload: Dict[str, Any]) -> APIResponse:
        return self.request.post(
            f"/api/vehicles/{vehicle_id}/revisions",
            data=payload,
            headers=self._headers(),
        )

    def update_revision(self, revision_id: int, payload: Dict[str, Any]) -> APIResponse:
        return self.request.put(
            f"/api/revisions/{revision_id}",
            data=payload,
            headers=self._headers(),
        )
