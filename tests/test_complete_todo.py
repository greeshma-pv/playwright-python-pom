from pages.todo_page import TodoPage


class TestCompleteTodo:

    def test_mark_single_todo_complete(self, todo_page: TodoPage):
        """Clicking toggle should mark item as completed"""
        todo_page.add_todo("Buy groceries")
        todo_page.complete_todo(0)
        assert todo_page.is_todo_completed(0)

    def test_mark_all_todos_complete(self, todo_page: TodoPage):
        """Toggle all should mark every item complete"""
        todo_page.add_multiple_todos(["Task 1", "Task 2", "Task 3"])
        todo_page.complete_all_todos()
        assert todo_page.is_todo_completed(0)
        assert todo_page.is_todo_completed(1)
        assert todo_page.is_todo_completed(2)

    def test_uncheck_completed_todo(self, todo_page: TodoPage):
        """Clicking toggle again should uncheck a completed item"""
        todo_page.add_todo("Buy groceries")
        todo_page.complete_todo(0)
        assert todo_page.is_todo_completed(0)
        todo_page.complete_todo(0)
        assert not todo_page.is_todo_completed(0)

    def test_filter_shows_completed_only(self, todo_page: TodoPage):
        """Completed filter should show only completed items"""
        todo_page.add_multiple_todos(["Task 1", "Task 2"])
        todo_page.complete_todo(0)
        todo_page.filter_by_completed()
        todo_page.verify_todo_count(1)
        todo_page.verify_todo_visible("Task 1")