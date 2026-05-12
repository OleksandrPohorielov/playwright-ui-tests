# UI Test Automation Project with Playwright

## Project Overview

This project contains end-to-end UI automated tests for a TodoMVC web application.

The goal of this project is to demonstrate UI test automation skills using Python, Playwright, pytest, and the Page Object Model design pattern.

Target application:

```text
https://demo.playwright.dev/todomvc
```

## Technologies Used

- Python
- Playwright
- pytest
- pytest-playwright
- Page Object Model
- Git
- GitHub Actions
- VS Code

## What is Tested

The automated test suite covers the following user scenarios:

- Opening the TodoMVC application
- Adding a todo item
- Completing a todo item
- Deleting a todo item
- Filtering active todos
- Filtering completed todos
- Clearing completed todos
- Validating empty input behavior

## Project Structure

```text
playwright-ui-tests/
├── tests/
│   └── test_todo_app.py
├── pages/
│   └── todo_page.py
├── requirements.txt
├── pytest.ini
├── README.md
├── .gitignore
└── .github/
    └── workflows/
        └── ui-tests.yml
```

## How to Install

Clone the repository:

```bash
git clone https://github.com/OleksandrPohorielov/playwright-ui-tests.git
cd playwright-ui-tests
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

Install Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Install Playwright browser:

```bash
python -m playwright install chromium
```

## How to Run Tests

Run all tests:

```bash
python -m pytest
```

Run smoke tests:

```bash
python -m pytest -m smoke
```

Run regression tests:

```bash
python -m pytest -m regression
```

Run negative tests:

```bash
python -m pytest -m negative
```

Run tests with the browser visible:

```bash
python -m pytest --headed
```

Run tests in Chromium:

```bash
python -m pytest --browser chromium
```

Run a specific test:

```bash
python -m pytest tests/test_todo_app.py::test_add_todo_item
```

## Example Output

```text
tests/test_todo_app.py::test_open_todo_app PASSED
tests/test_todo_app.py::test_add_todo_item PASSED
tests/test_todo_app.py::test_complete_todo_item PASSED
tests/test_todo_app.py::test_delete_todo_item PASSED
tests/test_todo_app.py::test_filter_active_todos PASSED
tests/test_todo_app.py::test_filter_completed_todos PASSED
tests/test_todo_app.py::test_clear_completed PASSED
tests/test_todo_app.py::test_empty_input_validation PASSED
```

## GitHub Actions

GitHub Actions workflow is configured to run UI tests automatically on:

- push to the `main` branch
- pull requests to the `main` branch
- manual workflow dispatch

The workflow installs Python dependencies, installs the Playwright Chromium browser, and runs the pytest test suite.

## Page Object Model

This project uses the Page Object Model pattern.

The `TodoPage` class contains reusable page actions and locators, such as:

- opening the application
- adding a todo item
- completing a todo item
- deleting a todo item
- filtering active todos
- filtering completed todos
- clearing completed todos
- getting todo items from the page

This keeps test cases readable, reusable, and easier to maintain.

## Future Improvements

- Add screenshot capture on failure
- Add Playwright trace viewer support
- Add HTML test report
- Add cross-browser testing for Chromium, Firefox, and WebKit
- Add reusable base page class
- Add test data management

## Project Status

Completed as a personal UI test automation portfolio project.