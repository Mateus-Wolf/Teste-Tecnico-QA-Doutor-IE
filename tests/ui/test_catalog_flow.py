import pytest
from playwright.sync_api import Page, expect

from tests.conftest import VALID_EMAIL, VALID_PASSWORD
from tests.pages.login_page import LoginPage
from tests.pages.catalog_page import CatalogPage
from tests.pages.detail_page import DetailPage


@pytest.mark.ui
def test_happy_path_login_open_manual_and_favorite(page: Page):
    """Fluxo feliz completo: Login -> Abrir manual de veiculo -> Favoritar."""
    login_page = LoginPage(page)
    catalog_page = CatalogPage(page)
    detail_page = DetailPage(page)

    login_page.goto()
    login_page.login(VALID_EMAIL, VALID_PASSWORD)

    expect(catalog_page.app).to_be_visible()
    expect(catalog_page.user_name).to_contain_text("Usuario QA")
    expect(catalog_page.vehicle_cards()).to_have_count(8)

    # Abrir manual do Chevrolet Onix
    catalog_page.open_vehicle("Chevrolet Onix")
    expect(detail_page.view).to_be_visible()
    expect(detail_page.title).to_have_text("Chevrolet Onix")
    expect(detail_page.spark_torque).to_be_visible()
    expect(detail_page.electrical_table).to_be_visible()

    # Voltar ao catalogo e favoritar o veiculo
    detail_page.go_back()
    expect(catalog_page.catalog_view).to_be_visible()
    catalog_page.toggle_favorite("Chevrolet Onix")
    expect(catalog_page.favorites_count).to_have_text("1")

    # Validar na aba de Favoritos
    catalog_page.go_to_favorites()
    expect(catalog_page.favorites_view).to_be_visible()
    expect(catalog_page.favorite_cards()).to_have_count(1)
    expect(catalog_page.favorite_cards().first).to_contain_text("Chevrolet Onix")


@pytest.mark.ui
def test_negative_login_invalid_email(page: Page):
    """Cenario negativo: tentativa de login com e-mail inexistente deve exibir erro."""
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("nao-existe@doutor-ie.com", VALID_PASSWORD)

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("inválidos")
    expect(login_page.screen).to_be_visible()


@pytest.mark.ui
def test_edge_search_no_results(authenticated_page: Page):
    """Cenario de borda: busca por termo inexistente nao retorna veiculos."""
    catalog_page = CatalogPage(authenticated_page)
    catalog_page.search("Ferrari Enzo 9999")

    expect(catalog_page.vehicle_cards()).to_have_count(0)


@pytest.mark.ui
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-02]: Aplicacao permite login com senha incorreta para e-mail valido.",
)
def test_bug02_login_wrong_password_should_be_rejected(page: Page):
    """Expoe [BUG-02]: Login com senha incorreta deveria ser rejeitado com mensagem de erro."""
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(VALID_EMAIL, "SenhaTotalmenteErrada")

    expect(login_page.error_message).to_be_visible()
    expect(login_page.screen).to_be_visible()


@pytest.mark.ui
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-07]: Busca no catalogo e case-sensitive e nao encontra 'TOYOTA'.",
)
def test_bug07_search_should_be_case_insensitive(authenticated_page: Page):
    """Expoe [BUG-07]: Busca por 'TOYOTA' deveria retornar 'Toyota Corolla'."""
    catalog_page = CatalogPage(authenticated_page)
    catalog_page.search("TOYOTA")

    expect(catalog_page.vehicle_cards()).to_have_count(1)
    expect(catalog_page.vehicle_cards().first).to_contain_text("Toyota Corolla")


@pytest.mark.ui
@pytest.mark.bug
@pytest.mark.xfail(
    strict=True,
    reason="Expoe [BUG-20]: Tela de detalhes divide fuelTankLiters por 10 (exibe 4,4 L em vez de 44 L).",
)
def test_bug20_detail_fuel_tank_should_match_api_liters(authenticated_page: Page):
    """Expoe [BUG-20]: Capacidade do tanque do Onix deveria exibir '44 L' e nao '4,4 L'."""
    catalog_page = CatalogPage(authenticated_page)
    detail_page = DetailPage(authenticated_page)

    catalog_page.open_vehicle("Chevrolet Onix")
    expect(detail_page.view).to_be_visible()
    expect(detail_page.fuel_tank).to_have_text("44 L")
