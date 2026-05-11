from playwright.sync_api import Page, expect


def test_open_todo_app(page: Page):
    page.goto("https://demo.playwright.dev/todomvc")
    todo_input = page.get_by_placeholder("What needs to be done?")
    expect(todo_input).to_be_visible()
    

def test_add_todo_item(page: Page):
    page.goto("https://demo.playwright.dev/todomvc")
    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill("Learn Playwright")
    todo_input.press("Enter")
    todo_item = page.get_by_role("listitem").get_by_text("Learn Playwright")
    expect(todo_item).to_be_visible()