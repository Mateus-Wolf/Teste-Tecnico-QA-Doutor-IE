from typing import Optional
from playwright.sync_api import Page, Locator


class RevisionPage:
    def __init__(self, page: Page):
        self.page = page
        self.view: Locator = page.get_by_test_id("revision-view")
        self.back_button: Locator = page.get_by_test_id("revision-back")
        self.vehicle_label: Locator = page.get_by_test_id("revision-vehicle")
        self.mode_label: Locator = page.get_by_test_id("revision-mode")
        self.mileage_input: Locator = page.get_by_test_id("revision-mileage")
        self.date_input: Locator = page.get_by_test_id("revision-date")
        self.type_select: Locator = page.get_by_test_id("revision-type")
        self.oil_changed_checkbox: Locator = page.get_by_test_id("revision-oil-changed")
        self.oil_fields: Locator = page.get_by_test_id("revision-oil-fields")
        self.oil_type_input: Locator = page.get_by_test_id("revision-oil-type")
        self.oil_quantity_input: Locator = page.get_by_test_id("revision-oil-quantity")
        self.notes_textarea: Locator = page.get_by_test_id("revision-notes")
        self.error_box: Locator = page.get_by_test_id("revision-error")
        self.save_draft_button: Locator = page.get_by_test_id("save-draft")
        self.complete_review_button: Locator = page.get_by_test_id("complete-review")
        self.revision_list: Locator = page.get_by_test_id("revision-list")
        self.revision_empty: Locator = page.get_by_test_id("revision-empty")

    def fill_form(
        self,
        mileage: Optional[str] = None,
        date: Optional[str] = None,
        revision_type: Optional[str] = None,
        oil_changed: bool = False,
        oil_type: Optional[str] = None,
        oil_quantity: Optional[str] = None,
        notes: Optional[str] = None,
    ) -> None:
        if mileage is not None:
            self.mileage_input.fill(str(mileage))
        if date is not None:
            self.date_input.fill(date)
        if revision_type is not None:
            self.type_select.select_option(revision_type)
        if oil_changed:
            self.oil_changed_checkbox.check()
            if oil_type is not None:
                self.oil_type_input.fill(oil_type)
            if oil_quantity is not None:
                self.oil_quantity_input.fill(str(oil_quantity))
        else:
            if self.oil_changed_checkbox.is_checked():
                self.oil_changed_checkbox.uncheck()
        if notes is not None:
            self.notes_textarea.fill(notes)

    def save_draft(self) -> None:
        self.save_draft_button.click()

    def complete_review(self) -> None:
        self.complete_review_button.click()

    def history_items(self) -> Locator:
        return self.revision_list.locator("> *")
