from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

class TodoPage:

    url = "https://demo.playwright.dev/todomvc"

    def __init__(self, page: Page):
        self.page = page
        self.todo_input = page.get_by_placeholder("What needs to be done?")

    def open(self):
        self.page.goto(self.url)
        expect(self.todo_input).to_be_visible()
    
    def add_task(self, task_name):
        self.todo_input.fill(task_name)
        self.todo_input.press("Enter")

    def get_task(self, task_name):
        return self.page.get_by_role("listitem").filter(has_text=task_name)