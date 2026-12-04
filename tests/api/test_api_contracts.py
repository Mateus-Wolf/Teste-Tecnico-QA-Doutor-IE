import pytest

from tests.conftest import VALID_EMAIL, VALID_PASSWORD
from tests.helpers.api_client import ApiClient


@pytest.mark.api
def test_api_login_valid_contract(api_client: ApiClient):
    """POST /api/login retorna 200 e contrato com token, name e email."""
    res = api_client.login(VALID_EMAIL, VALID_PASSWORD)
    assert res.status == 200
    body = res.json()
    assert "token" in body and isinstance(body["token"], str)
    assert body["email"] == VALID_EMAIL
    assert "name" in body


@pytest.mark.api
def test_api_login_invalid_email_returns_401(api_client: ApiClient):
    """POST /api/login com e-mail inexistente retorna 401."""
    res = api_client.login("invalido@doutor-ie.com", VALID_PASSWORD)
    assert res.status == 401


@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-02]: POST /api/login retorna 200 mesmo com senha vazia.",
)
def test_api_bug02_login_empty_password_should_return_401(api_client: ApiClient):
    """Expoe [BUG-02]: POST /api/login com senha vazia deveria retornar 400 ou 401."""
    res = api_client.login(VALID_EMAIL, "")
    assert res.status in (400, 401), f"Esperado 400/401, obtido {res.status}"


@pytest.mark.api
def test_api_vehicles_catalog_and_pagination(api_client: ApiClient):
    """GET /api/vehicles retorna catalogo e respeita o limite ?limit= da paginacao."""
    res_all = api_client.get_vehicles()
    assert res_all.status == 200
    body_all = res_all.json()
    assert "total" in body_all and isinstance(body_all["total"], int)
    assert "data" in body_all and isinstance(body_all["data"], list)
    assert len(body_all["data"]) > 0
    first_vehicle = body_all["data"][0]
    assert isinstance(first_vehicle.get("id"), int)
    assert isinstance(first_vehicle.get("brand"), str) and first_vehicle["brand"]
    assert isinstance(first_vehicle.get("model"), str) and first_vehicle["model"]
    assert isinstance(first_vehicle.get("year"), int)

    res_page = api_client.get_vehicles(page=1, limit=3)
    assert res_page.status == 200
    body_page = res_page.json()
    assert len(body_page["data"]) <= 3


@pytest.mark.api
def test_api_vehicle_specs_contract(api_client: ApiClient):
    """GET /api/vehicles/:id/specs retorna contrato tecnico completo."""
    res = api_client.get_vehicle_specs(1)
    assert res.status == 200
    specs = res.json()
    assert isinstance(specs.get("sparkPlugTorqueNm"), (int, float))
    assert isinstance(specs.get("brakeFluid"), str) and specs["brakeFluid"]
    assert isinstance(specs.get("engineOil"), dict)
    assert isinstance(specs["engineOil"].get("type"), str) and specs["engineOil"]["type"]
    assert isinstance(specs["engineOil"].get("capacityLiters"), (int, float))
    assert isinstance(specs.get("fuelTankLiters"), (int, float))
    assert isinstance(specs.get("oilChangeIntervalKm"), int)


@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-16]: GET /api/vehicles/99999 retorna 200 em vez de 404.",
)
def test_api_bug16_vehicle_not_found_returns_404(api_client: ApiClient):
    """Expoe [BUG-16]: GET /api/vehicles/:id para ID inexistente deveria retornar 404."""
    res = api_client.get_vehicle(99999)
    assert res.status == 404


@pytest.mark.api
def test_api_favorites_crud_isolated_by_session(api_client: ApiClient):
    """GET/POST/DELETE /api/favorites isolados por X-Session-Id."""
    initial = api_client.get_favorites()
    assert initial.status == 200
    assert initial.json()["count"] == 0

    add_res = api_client.add_favorite(1)
    assert add_res.status in (200, 201)

    after_add = api_client.get_favorites()
    assert after_add.status == 200
    assert after_add.json()["count"] == 1

    del_res = api_client.remove_favorite(1)
    assert del_res.status in (200, 204)

    after_del = api_client.get_favorites()
    assert after_del.status == 200
    assert after_del.json()["count"] == 0


@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-17]: Paginacao page=1&limit=2 pula os 2 primeiros veiculos (offset page*limit).",
)
def test_api_bug17_vehicles_pagination_page1_should_start_at_first_vehicle(api_client: ApiClient):
    """Expoe [BUG-17]: GET /api/vehicles?page=1&limit=2 deveria retornar os veiculos id 1 e 2."""
    res_all = api_client.get_vehicles()
    first_id = res_all.json()["data"][0]["id"]

    res_page1 = api_client.get_vehicles(page=1, limit=2)
    assert res_page1.status == 200
    page1_ids = [v["id"] for v in res_page1.json()["data"]]
    assert page1_ids[0] == first_id, (
        f"Esperado iniciar no veiculo id={first_id}, mas page=1 retornou {page1_ids}"
    )


@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-18]: POST /api/favorites aceita vehicleId inexistente (99999) e permite duplicatas.",
)
def test_api_bug18_favorites_reject_nonexistent_and_duplicates(api_client: ApiClient):
    """Expoe [BUG-18]: Favoritos deve rejeitar vehicleId inexistente e evitar duplicatas."""
    res_invalid = api_client.add_favorite(99999)
    api_client.add_favorite(1)
    api_client.add_favorite(1)
    favs = api_client.get_favorites().json()

    assert res_invalid.status in (400, 404), (
        f"Esperado 400/404 para vehicleId=99999, obtido {res_invalid.status}"
    )
    assert favs["count"] == 1 and len(favs["data"]) == 1, (
        f"Favoritos duplicados permitidos: count={favs['count']}, data={len(favs['data'])}"
    )


@pytest.mark.api
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-19]: POST /api/favorites aceita requisicoes sem token de autenticacao.",
)
def test_api_bug19_favorites_should_require_authentication(api_client: ApiClient):
    """Expoe [BUG-19]: Rotas de favoritos deveriam exigir autenticacao (401 sem token)."""
    res = api_client.add_favorite(1)
    assert res.status == 401, f"Esperado 401 sem token de autenticacao, obtido {res.status}"
