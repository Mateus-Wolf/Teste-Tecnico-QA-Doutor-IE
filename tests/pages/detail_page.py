from playwright.sync_api import Page, Locator


class DetailPage:
    def __init__(self, page: Page):
        self.page = page
        self.view: Locator = page.get_by_test_id("detail-view")
        self.back_button: Locator = page.get_by_test_id("detail-back")
        self.title: Locator = page.get_by_test_id("detail-title")
        self.start_review_button: Locator = page.get_by_test_id("start-review")
        self.spark_torque: Locator = page.get_by_test_id("spec-spark-torque")
        self.wheel_torque: Locator = page.get_by_test_id("spec-wheel-torque")
        self.oil_type: Locator = page.get_by_test_id("spec-oil-type")
        self.brake_fluid: Locator = page.get_by_test_id("spec-brake-fluid")
        self.fuel_tank: Locator = page.get_by_test_id("spec-fuel-tank")
        self.oil_interval: Locator = page.get_by_test_id("spec-oil-interval")
        self.electrical_table: Locator = page.get_by_test_id("electrical-table")

    def start_review(self) -> None:
        self.start_review_button.click()

    def go_back(self) -> None:
        self.back_button.click()
