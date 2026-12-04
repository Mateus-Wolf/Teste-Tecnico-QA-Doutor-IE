import uuid
from typing import Generator
import pytest
from playwright.sync_api import Playwright, Page, APIRequestContext, expect

from tests.helpers.api_client import ApiClient
from tests.pages.login_page import LoginPage
from tests.pages.catalog_page import CatalogPage
from tests.pages.detail_page import DetailPage
from tests.pages.revision_page import RevisionPage

VALID_EMAIL = "qa@doutor-ie.com"
VALID_PASSWORD = "Teste123"


@pytest.fixture
def api_request_context(
    playwright: Playwright, base_url: str
) -> Generator[APIRequestContext, None, None]:
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


@pytest.fixture
def api_client(api_request_context: APIRequestContext) -> ApiClient:
    """Retorna um ApiClient com X-Session-Id unico para isolar cada teste."""
    return ApiClient(api_request_context)


@pytest.fixture(autouse=True)
def _isolate_ui_session(request: pytest.FixtureRequest) -> None:
    """Injeta X-Session-Id unico nos testes de UI para isolar favoritos e revisoes em memoria."""
    if "page" in request.fixturenames:
        page: Page = request.getfixturevalue("page")
        page.set_extra_http_headers({"X-Session-Id": f"qa-ui-{uuid.uuid4().hex[:12]}"})


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def catalog_page(page: Page) -> CatalogPage:
    return CatalogPage(page)


@pytest.fixture
def detail_page(page: Page) -> DetailPage:
    return DetailPage(page)


@pytest.fixture
def revision_page(page: Page) -> RevisionPage:
    return RevisionPage(page)


@pytest.fixture
def authenticated_page(page: Page) -> Page:
    """Realiza login valido na aplicacao e aguarda o catalogo carregar."""
    lp = LoginPage(page)
    cp = CatalogPage(page)
    lp.goto()
    lp.login(VALID_EMAIL, VALID_PASSWORD)
    expect(cp.app).to_be_visible()
    expect(cp.vehicle_cards().first).to_be_visible()
    return page
