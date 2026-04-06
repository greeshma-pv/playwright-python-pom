from playwright.sync_api import Page, expect


class TodoPage:
    """
    Page Object for TodoMVC React App
    URL: https://todomvc.com/examples/react/dist/
    """

    def __init__(self, page: Page):
        self.page = page

        # ── Locators ──────────────────────────
        self.input_box        = page.get_by_placeholder("What needs to be done?")
        self.todo_items       = page.locator(".todo-list li")
        self.toggle_all       = page.locator(".toggle-all")
        self.items_count      = page.locator(".todo-count")
        self.clear_completed  = page.locator(".clear-completed")

        # Filter buttons
        self.filter_all       = page.get_by_role("link", name="All")
        self.filter_active    = page.get_by_role("link", name="Active")
        self.filter_completed = page.get_by_role("link", name="Completed")

    # ── Navigation ────────────────────────────
    def navigate(self):
        self.page.goto("/")

    # ── Actions ───────────────────────────────
    def add_todo(self, text: str):
        self.input_box.fill(text)
        self.input_box.press("Enter")

    def add_multiple_todos(self, items: list):
        for item in items:
            self.add_todo(item)

    def complete_todo(self, index: int):
        self.todo_items.nth(index).locator(".toggle").click()

    def complete_all_todos(self):
        self.toggle_all.click()

    def delete_todo(self, index: int):
        item = self.todo_items.nth(index)
        item.hover()
        item.locator(".destroy").click()

    def clear_completed_todos(self):
        self.clear_completed.click()

    def filter_by_active(self):
        self.filter_active.click()

    def filter_by_completed(self):
        self.filter_completed.click()

    def filter_by_all(self):
        self.filter_all.click()

    # ── Getters & Assertions ──────────────────
    def get_todo_count(self) -> int:
        return self.todo_items.count()

    def get_item_text(self, index: int) -> str:
        return self.todo_items.nth(index).inner_text()

    def get_items_left_text(self) -> str:
        return self.items_count.inner_text()

    def is_todo_completed(self, index: int) -> bool:
        return "completed" in self.todo_items.nth(index).get_attribute("class")

    def verify_todo_visible(self, text: str):
        expect(self.page.get_by_text(text)).to_be_visible()

    def verify_todo_count(self, count: int):
        expect(self.todo_items).to_have_count(count)