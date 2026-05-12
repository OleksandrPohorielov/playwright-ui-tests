import pytest
from playwright.sync_api import Page, expect
from pages.todo_page import TodoPage

@pytest.mark.smoke
def test_open_todo_app(page: Page):
    todo_page = TodoPage(page)

    todo_page.open()

@pytest.mark.smoke
def test_add_todo_item(page: Page):
    todo_page = TodoPage(page)

    todo_page.open()
    todo_page.add_task("buy milk")

    todo_item = todo_page.get_task("buy milk")

    expect(todo_item).to_be_visible()

@pytest.mark.regression
def test_complete_todo_item(page: Page):
    task_name = "Complete Playwright task"

    todo_page = TodoPage(page)

    todo_page.open()
    todo_page.add_task(task_name)
    todo_page.complete_task(task_name)

    todo_item = todo_page.get_task(task_name)

    expect(todo_item).to_have_class("completed")

@pytest.mark.regression
def test_delete_todo_item(page: Page):
    task_name = "Delete this task"

    todo_page = TodoPage(page)

    todo_page.open()
    todo_page.add_task(task_name)
    todo_page.delete_task(task_name)

    expect(todo_page.get_task(task_name)).not_to_be_visible()

@pytest.mark.regression
def test_filter_active_todos(page: Page):
    active_task = "Active task"
    completed_task = "Completed task"

    todo_page = TodoPage(page)

    todo_page.open()
    todo_page.add_task(active_task)
    todo_page.add_task(completed_task)
    todo_page.complete_task(completed_task)
    todo_page.filter_active_tasks()

    expect(todo_page.get_task(active_task)).to_be_visible()
    expect(todo_page.get_task(completed_task)).not_to_be_visible()

@pytest.mark.regression
def test_filter_completed_todos(page: Page):
    active_task = "Active task"
    completed_task = "Completed task"

    todo_page = TodoPage(page)

    todo_page.open()
    todo_page.add_task(active_task)
    todo_page.add_task(completed_task)
    todo_page.complete_task(completed_task)
    todo_page.filter_completed_tasks()

    expect(todo_page.get_task(completed_task)).to_be_visible()
    expect(todo_page.get_task(active_task)).not_to_be_visible()

@pytest.mark.regression
def test_clear_completed(page: Page):
    active_task = "Active task"
    completed_task = "Completed task"

    todo_page = TodoPage(page)

    todo_page.open()
    todo_page.add_task(active_task)
    todo_page.add_task(completed_task)
    todo_page.complete_task(completed_task)
    todo_page.clear_completed()

    expect(todo_page.get_task(completed_task)).not_to_be_visible()
    expect(todo_page.get_task(active_task)).to_be_visible()

@pytest.mark.negative
def test_empty_input_validation(page: Page):
    empty_task = "   "

    todo_page = TodoPage(page)

    todo_page.open()
    todo_page.add_task(empty_task)

    items = todo_page.get_all_items()

    expect(items).to_have_count(0)