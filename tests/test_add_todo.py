import pytest
from pages.todo_page import TodoPage


class TestAddTodo:

    def test_add_single_todo(self, todo_page: TodoPage):
        """Adding one item should show it in the list"""
        todo_page.add_todo("Buy groceries")
        todo_page.verify_todo_visible("Buy groceries")
        todo_page.verify_todo_count(1)

    def test_add_multiple_todos(self, todo_page: TodoPage):
        """Adding multiple items should all appear in list"""
        items = ["Buy groceries", "Walk the dog", "Read a book"]
        todo_page.add_multiple_todos(items)
        todo_page.verify_todo_count(3)

    def test_empty_todo_not_added(self, todo_page: TodoPage):
        """Pressing Enter on empty input should not add any item"""
        todo_page.input_box.press("Enter")
        todo_page.verify_todo_count(0)

    def test_item_count_updates(self, todo_page: TodoPage):
        """Items left counter should update correctly"""
        todo_page.add_todo("Task one")
        todo_page.add_todo("Task two")
        assert "2" in todo_page.get_items_left_text()