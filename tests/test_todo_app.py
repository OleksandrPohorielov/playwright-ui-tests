from playwright.sync_api import Page, expect

def test_open_todo_app(page: Page):
    page.goto("https://demo.playwright.dev/todomvc")
    todo_input = page.get_by_placeholder("What needs to be done?")
    expect(todo_input).to_be_visible()