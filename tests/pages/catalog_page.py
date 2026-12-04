from playwright.sync_api import Page, Locator


class CatalogPage:
    def __init__(self, page: Page):
        self.page = page
        self.app: Locator = page.get_by_test_id("app")
        self.catalog_view: Locator = page.get_by_test_id("catalog-view")
        self.favorites_view: Locator = page.get_by_test_id("favorites-view")
        self.nav_catalog: Locator = page.get_by_test_id("nav-catalog")
        self.nav_favorites: Locator = page.get_by_test_id("nav-favorites")
        self.favorites_count: Locator = page.get_by_test_id("favorites-count")
        self.user_name: Locator = page.get_by_test_id("user-name")
        self.logout_button: Locator = page.get_by_test_id("logout-btn")
        self.search_input: Locator = page.get_by_test_id("search-input")
        self.sort_year_button: Locator = page.get_by_test_id("sort-year")
        self.vehicle_grid: Locator = page.get_by_test_id("vehicle-grid")
        self.favorites_grid: Locator = page.get_by_test_id("favorites-grid")
        self.empty_state: Locator = page.get_by_test_id("empty-state")
        self.favorites_empty: Locator = page.get_by_test_id("favorites-empty")

    def vehicle_cards(self) -> Locator:
        return self.vehicle_grid.get_by_test_id("vehicle-card")

    def favorite_cards(self) -> Locator:
        return self.favorites_grid.get_by_test_id("vehicle-card")

    def card_by_title(self, title: str) -> Locator:
        return self.vehicle_cards().filter(has_text=title).first

    def search(self, term: str) -> None:
        self.search_input.fill(term)

    def open_vehicle(self, title: str) -> None:
        self.card_by_title(title).get_by_test_id("open-vehicle").click()

    def toggle_favorite(self, title: str) -> None:
        card = self.card_by_title(title)
        card.locator("button:not([data-testid='open-vehicle'])").click()

    def go_to_favorites(self) -> None:
        self.nav_favorites.click()

    def go_to_catalog(self) -> None:
        self.nav_catalog.click()
