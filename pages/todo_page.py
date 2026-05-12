from playwright.sync_api import Page, expect


class TodoPage:
    URL = "https://demo.playwright.dev/todomvc"

    def __init__(self, page: Page):
        self.page = page
        self.todo_input = page.get_by_placeholder("What needs to be done?")

    def open(self):
        self.page.goto(self.URL)
        expect(self.todo_input).to_be_visible()

    def add_task(self, task_name: str):
        self.todo_input.fill(task_name)
        self.todo_input.press("Enter")

    def get_task(self, task_name: str):
        return self.page.get_by_role("listitem").filter(has_text=task_name)

    def get_all_items(self):
        return self.page.get_by_role("listitem")

    def complete_task(self, task_name: str):
        todo_item = self.get_task(task_name)
        todo_item.locator(".toggle").check()

    def delete_task(self, task_name: str):
        todo_item = self.get_task(task_name)
        todo_item.hover()
        todo_item.locator(".destroy").click()

    def filter_active_tasks(self):
        self.page.get_by_role("link", name="Active").click()

    def filter_completed_tasks(self):
        self.page.get_by_role("link", name="Completed").click()

    def clear_completed(self):
        self.page.get_by_role("button", name="Clear completed").click()