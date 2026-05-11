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


def test_complete_todo_item(page: Page):
    task_name = "Complete Playwright task"

    page.goto("https://demo.playwright.dev/todomvc")

    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill(task_name)
    todo_input.press("Enter")

    todo_item = page.get_by_role("listitem").filter(has_text=task_name)
    checkbox = todo_item.locator(".toggle")

    checkbox.check()

    expect(checkbox).to_be_checked()
    expect(todo_item).to_have_class("completed")
    
def test_delete_todo_item(page: Page):
    task_name = "Delete this task"

    page.goto("https://demo.playwright.dev/todomvc")
    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill(task_name)
    todo_input.press("Enter")

    todo_item = page.get_by_role("listitem").filter(has_text=task_name)
    todo_item.hover()

    delete_button = todo_item.locator(".destroy")
    delete_button.click()

    expect(todo_item).not_to_be_visible()
    
