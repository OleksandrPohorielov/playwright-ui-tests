from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page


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


def test_filter_active_todos(page: Page):
    active_task = "Active task"
    completed_task = "Completed task"

    page.goto("https://demo.playwright.dev/todomvc")
    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill(active_task)
    todo_input.press("Enter")
    todo_input.fill(completed_task)
    todo_input.press("Enter")

    completed_item = page.get_by_role("listitem").filter(has_text=completed_task)
    completed_item.locator(".toggle").check()

    page.get_by_role("link", name="Active").click()

    expect(page.get_by_text(active_task)).to_be_visible()
    expect(page.get_by_text(completed_task)).not_to_be_visible()


def test_filter_completed_todos(page: Page):
    active_task = "Active task"
    completed_task = "Completed task"

    page.goto("https://demo.playwright.dev/todomvc")
    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill(active_task)
    todo_input.press("Enter")
    todo_input.fill(completed_task)
    todo_input.press("Enter")

    completed_item = page.get_by_role("listitem").filter(has_text=completed_task)
    completed_item.locator(".toggle").check()

    page.get_by_role("link", name="Completed").click()

    expect(page.get_by_text(completed_task)).to_be_visible()
    expect(page.get_by_text(active_task)).not_to_be_visible()


def test_clear_completed(page: Page):
    active_task = "Active task"
    completed_task = "Completed task"

    page.goto("https://demo.playwright.dev/todomvc")
    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill(active_task)
    todo_input.press("Enter")
    todo_input.fill(completed_task)
    todo_input.press("Enter")

    completed_item = page.get_by_role("listitem").filter(has_text=completed_task)
    completed_item.locator(".toggle").check()

    page.get_by_role("button", name="clear completed").click()

    expect(page.get_by_text(completed_task)).not_to_be_visible()
    expect(page.get_by_text(active_task)).to_be_visible()

def test_empty_input_validation(page: Page):
    empty_task = "   "  # Input with only whitespace

    page.goto("https://demo.playwright.dev/todomvc")
    
    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill(empty_task)
    todo_input.press("Enter")

    items = page.get_by_role("listitem")
    expect(items).to_have_count(0)