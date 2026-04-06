from pages.todo_page import TodoPage


class TestDeleteTodo:

    def test_delete_single_todo(self, todo_page: TodoPage):
        """Hovering and clicking destroy should remove the item"""
        todo_page.add_todo("Buy groceries")
        todo_page.delete_todo(0)
        todo_page.verify_todo_count(0)

    def test_clear_all_completed(self, todo_page: TodoPage):
        """Clear completed button should remove all completed items"""
        todo_page.add_multiple_todos(["Task 1", "Task 2", "Task 3"])
        todo_page.complete_todo(0)
        todo_page.complete_todo(1)
        todo_page.clear_completed_todos()
        todo_page.verify_todo_count(1)
        todo_page.verify_todo_visible("Task 3")

    def test_filter_active_after_delete(self, todo_page: TodoPage):
        """Active filter should show only non-completed items"""
        todo_page.add_multiple_todos(["Task 1", "Task 2"])
        todo_page.complete_todo(0)
        todo_page.filter_by_active()
        todo_page.verify_todo_count(1)
        todo_page.verify_todo_visible("Task 2")

    def test_count_updates_after_delete(self, todo_page: TodoPage):
        """Item counter should decrease after deletion"""
        todo_page.add_multiple_todos(["Task 1", "Task 2"])
        todo_page.delete_todo(0)
        assert "1" in todo_page.get_items_left_text()