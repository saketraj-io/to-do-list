# coding=utf-8
"""
Professional Task Manager CLI Application
A feature-rich command-line task management system with priorities, timestamps, and colored output.
"""

import json
import os
from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any
import sys

# ANSI Color codes for terminal output
class Colors:
    """ANSI color codes for colored terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class Priority(Enum):
    """Task priority levels"""
    LOW = 1
    MEDIUM = 2
    HIGH = 3

    def __str__(self) -> str:
        return self.name


class Task:
    """Represents a single task with metadata"""
    
    def __init__(
        self,
        task_id: int,
        title: str,
        description: str,
        priority: Priority = Priority.MEDIUM,
        is_completed: bool = False,
        created_at: Optional[str] = None,
        completed_at: Optional[str] = None
    ):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.is_completed = is_completed
        self.created_at = created_at or self._get_current_timestamp()
        self.completed_at = completed_at

    def to_dict(self) -> Dict[str, Any]:
        """Convert task to dictionary for JSON serialization"""
        return {
            'id': self.task_id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority.name,
            'completed': self.is_completed,
            'created_at': self.created_at,
            'completed_at': self.completed_at
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> 'Task':
        """Create task from dictionary"""
        return Task(
            task_id=data['id'],
            title=data['title'],
            description=data['description'],
            priority=Priority[data['priority']],
            is_completed=data['completed'],
            created_at=data['created_at'],
            completed_at=data['completed_at']
        )

    @staticmethod
    def _get_current_timestamp() -> str:
        """Get current timestamp in readable format"""
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    def mark_completed(self) -> None:
        """Mark task as completed with timestamp"""
        self.is_completed = True
        self.completed_at = self._get_current_timestamp()

    def mark_incomplete(self) -> None:
        """Mark task as incomplete"""
        self.is_completed = False
        self.completed_at = None

    def get_status_icon(self) -> str:
        """Get status icon for display"""
        return '✓' if self.is_completed else '○'

    def get_priority_color(self) -> str:
        """Get color code based on priority"""
        if self.priority == Priority.HIGH:
            return Colors.RED
        elif self.priority == Priority.MEDIUM:
            return Colors.YELLOW
        else:
            return Colors.GREEN

    def __str__(self) -> str:
        """String representation of task for display"""
        status_icon = self.get_status_icon()
        priority_color = self.get_priority_color()
        
        status_text = f"{priority_color}[{self.priority}]{Colors.RESET}"
        completed_text = f"{Colors.GREEN}(Completed){Colors.RESET}" if self.is_completed else ""
        
        display_title = f"{Colors.BOLD}{self.title}{Colors.RESET}" if not self.is_completed else self.title
        
        return f"{status_icon} {display_title} - {self.description}\n  {status_text} | Created: {self.created_at} {completed_text}"


class TaskManager:
    """Manages task storage and operations"""
    
    DATA_FILE = 'tasks_data.json'
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.load_tasks()

    def add_task(self, title: str, description: str, priority: Priority = Priority.MEDIUM) -> Task:
        """Add a new task to the manager"""
        task_id = self._get_next_id()
        task = Task(task_id, title, description, priority)
        self.tasks.append(task)
        self.save_tasks()
        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return sorted(self.tasks, key=lambda t: (t.is_completed, -t.priority.value))

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get task by ID"""
        return next((task for task in self.tasks if task.task_id == task_id), None)

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None
    ) -> Optional[Task]:
        """Update task details"""
        task = self.get_task_by_id(task_id)
        if task:
            if title:
                task.title = title
            if description:
                task.description = description
            if priority:
                task.priority = priority
            self.save_tasks()
        return task

    def mark_task_completed(self, task_id: int) -> Optional[Task]:
        """Mark task as completed"""
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_completed()
            self.save_tasks()
        return task

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """Mark task as incomplete"""
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_incomplete()
            self.save_tasks()
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task"""
        self.tasks = [t for t in self.tasks if t.task_id != task_id]
        self.save_tasks()
        return True

    def clear_completed_tasks(self) -> int:
        """Delete all completed tasks"""
        initial_count = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t.is_completed]
        deleted_count = initial_count - len(self.tasks)
        if deleted_count > 0:
            self.save_tasks()
        return deleted_count

    def save_tasks(self) -> None:
        """Save tasks to JSON file"""
        try:
            with open(self.DATA_FILE, 'w') as file:
                data = [task.to_dict() for task in self.tasks]
                json.dump(data, file, indent=2)
        except IOError as e:
            print(f"{Colors.RED}Error saving tasks: {e}{Colors.RESET}")

    def load_tasks(self) -> None:
        """Load tasks from JSON file"""
        try:
            if os.path.exists(self.DATA_FILE):
                with open(self.DATA_FILE, 'r') as file:
                    data = json.load(file)
                    self.tasks = [Task.from_dict(task_data) for task_data in data]
        except IOError as e:
            print(f"{Colors.RED}Error loading tasks: {e}{Colors.RESET}")
        except json.JSONDecodeError:
            print(f"{Colors.RED}Error: Corrupted task file. Starting fresh.{Colors.RESET}")
            self.tasks = []

    def _get_next_id(self) -> int:
        """Generate next task ID"""
        return max([t.task_id for t in self.tasks], default=0) + 1


class InputValidator:
    """Validates user input"""
    
    @staticmethod
    def validate_title(title: str) -> bool:
        """Validate task title"""
        return bool(title and title.strip() and len(title.strip()) <= 100)

    @staticmethod
    def validate_description(description: str) -> bool:
        """Validate task description"""
        return bool(description and description.strip() and len(description.strip()) <= 500)

    @staticmethod
    def validate_priority(priority_str: str) -> Optional[Priority]:
        """Validate and parse priority"""
        try:
            return Priority[priority_str.upper()]
        except KeyError:
            return None

    @staticmethod
    def validate_task_id(task_id_str: str) -> Optional[int]:
        """Validate and parse task ID"""
        try:
            task_id = int(task_id_str)
            return task_id if task_id > 0 else None
        except ValueError:
            return None


class UIFormatter:
    """Handles UI formatting and display"""
    
    @staticmethod
    def print_header(text: str) -> None:
        """Print formatted header"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 60}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{text.center(60)}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 60}{Colors.RESET}\n")

    @staticmethod
    def print_section(text: str) -> None:
        """Print section separator"""
        print(f"\n{Colors.BOLD}{Colors.BLUE}{text}{Colors.RESET}")
        print(f"{Colors.BLUE}{'-' * len(text)}{Colors.RESET}")

    @staticmethod
    def print_success(message: str) -> None:
        """Print success message"""
        print(f"{Colors.GREEN}✓ {message}{Colors.RESET}")

    @staticmethod
    def print_error(message: str) -> None:
        """Print error message"""
        print(f"{Colors.RED}✗ {message}{Colors.RESET}")

    @staticmethod
    def print_info(message: str) -> None:
        """Print info message"""
        print(f"{Colors.CYAN}ℹ {message}{Colors.RESET}")

    @staticmethod
    def print_menu() -> None:
        """Print main menu"""
        UIFormatter.print_header("Task Manager CLI")
        print(f"{Colors.BOLD}Main Menu:{Colors.RESET}")
        print("  1. View All Tasks")
        print("  2. Add New Task")
        print("  3. View Task Details")
        print("  4. Mark Task Complete")
        print("  5. Mark Task Incomplete")
        print("  6. Update Task")
        print("  7. Delete Task")
        print("  8. Clear Completed Tasks")
        print("  9. Exit")
        print(f"\n{Colors.CYAN}Enter your choice (1-9):{Colors.RESET} ", end="")

    @staticmethod
    def print_tasks(tasks: List[Task]) -> None:
        """Print all tasks in formatted table"""
        if not tasks:
            UIFormatter.print_info("No tasks found. Add a new task to get started!")
            return

        UIFormatter.print_section("Tasks")
        for idx, task in enumerate(tasks, 1):
            print(f"\n{idx}. {task}")

    @staticmethod
    def get_priority_choice() -> Optional[Priority]:
        """Get priority choice from user"""
        print(f"\n{Colors.BOLD}Priority Levels:{Colors.RESET}")
        print("  1. Low")
        print("  2. Medium")
        print("  3. High")
        
        while True:
            choice = input(f"{Colors.CYAN}Select priority (1-3):{Colors.RESET} ").strip()
            if choice == '1':
                return Priority.LOW
            elif choice == '2':
                return Priority.MEDIUM
            elif choice == '3':
                return Priority.HIGH
            else:
                UIFormatter.print_error("Invalid choice. Please enter 1, 2, or 3.")


class TaskManagerApp:
    """Main application class"""
    
    def __init__(self):
        self.task_manager = TaskManager()

    def run(self) -> None:
        """Run the application main loop"""
        while True:
            UIFormatter.print_menu()
            choice = input().strip()

            if choice == '1':
                self.view_all_tasks()
            elif choice == '2':
                self.add_new_task()
            elif choice == '3':
                self.view_task_details()
            elif choice == '4':
                self.mark_task_completed()
            elif choice == '5':
                self.mark_task_incomplete()
            elif choice == '6':
                self.update_task()
            elif choice == '7':
                self.delete_task()
            elif choice == '8':
                self.clear_completed_tasks()
            elif choice == '9':
                self.exit_app()
            else:
                UIFormatter.print_error("Invalid choice. Please enter a number between 1 and 9.")

    def view_all_tasks(self) -> None:
        """Display all tasks"""
        tasks = self.task_manager.get_all_tasks()
        UIFormatter.print_tasks(tasks)

    def add_new_task(self) -> None:
        """Add a new task"""
        UIFormatter.print_section("Add New Task")
        
        # Get title
        while True:
            title = input(f"{Colors.CYAN}Task title (max 100 chars):{Colors.RESET} ").strip()
            if InputValidator.validate_title(title):
                break
            UIFormatter.print_error("Title is required and must be 100 characters or less.")

        # Get description
        while True:
            description = input(f"{Colors.CYAN}Task description (max 500 chars):{Colors.RESET} ").strip()
            if InputValidator.validate_description(description):
                break
            UIFormatter.print_error("Description is required and must be 500 characters or less.")

        # Get priority
        priority = UIFormatter.get_priority_choice()

        # Create task
        task = self.task_manager.add_task(title, description, priority)
        UIFormatter.print_success(f"Task '{title}' created successfully with ID {task.task_id}!")

    def view_task_details(self) -> None:
        """View details of a specific task"""
        UIFormatter.print_section("View Task Details")
        tasks = self.task_manager.get_all_tasks()
        
        if not tasks:
            UIFormatter.print_info("No tasks available.")
            return

        UIFormatter.print_tasks(tasks)
        
        while True:
            task_id_str = input(f"\n{Colors.CYAN}Enter task ID to view details:{Colors.RESET} ").strip()
            task_id = InputValidator.validate_task_id(task_id_str)
            
            if task_id is None:
                UIFormatter.print_error("Invalid task ID. Please enter a valid number.")
                continue

            task = self.task_manager.get_task_by_id(task_id)
            if task:
                UIFormatter.print_section(f"Task #{task.task_id}")
                print(f"Title: {Colors.BOLD}{task.title}{Colors.RESET}")
                print(f"Description: {task.description}")
                print(f"Priority: {task.get_priority_color()}{task.priority}{Colors.RESET}")
                print(f"Status: {Colors.GREEN if task.is_completed else Colors.YELLOW}{'Completed' if task.is_completed else 'Pending'}{Colors.RESET}")
                print(f"Created: {task.created_at}")
                if task.completed_at:
                    print(f"Completed: {task.completed_at}")
                break
            else:
                UIFormatter.print_error(f"Task with ID {task_id} not found.")

    def mark_task_completed(self) -> None:
        """Mark a task as completed"""
        UIFormatter.print_section("Mark Task as Completed")
        task_id = self._get_task_id_from_user()
        
        if task_id:
            task = self.task_manager.mark_task_completed(task_id)
            if task:
                UIFormatter.print_success(f"Task '{task.title}' marked as completed!")
            else:
                UIFormatter.print_error(f"Task with ID {task_id} not found.")

    def mark_task_incomplete(self) -> None:
        """Mark a task as incomplete"""
        UIFormatter.print_section("Mark Task as Incomplete")
        task_id = self._get_task_id_from_user()
        
        if task_id:
            task = self.task_manager.mark_task_incomplete(task_id)
            if task:
                UIFormatter.print_success(f"Task '{task.title}' marked as incomplete!")
            else:
                UIFormatter.print_error(f"Task with ID {task_id} not found.")

    def update_task(self) -> None:
        """Update task details"""
        UIFormatter.print_section("Update Task")
        task_id = self._get_task_id_from_user()
        
        if not task_id:
            return

        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            UIFormatter.print_error(f"Task with ID {task_id} not found.")
            return

        print(f"\nCurrent task: {task.title}")
        print("(Press Enter to skip updating a field)\n")

        # Update title
        new_title = input(f"{Colors.CYAN}New title:{Colors.RESET} ").strip()
        if new_title and not InputValidator.validate_title(new_title):
            UIFormatter.print_error("Invalid title.")
            return

        # Update description
        new_description = input(f"{Colors.CYAN}New description:{Colors.RESET} ").strip()
        if new_description and not InputValidator.validate_description(new_description):
            UIFormatter.print_error("Invalid description.")
            return

        # Update priority
        new_priority = None
        priority_choice = input(f"{Colors.CYAN}Update priority? (y/n):{Colors.RESET} ").strip().lower()
        if priority_choice == 'y':
            new_priority = UIFormatter.get_priority_choice()

        self.task_manager.update_task(task_id, new_title or None, new_description or None, new_priority)
        UIFormatter.print_success("Task updated successfully!")

    def delete_task(self) -> None:
        """Delete a task"""
        UIFormatter.print_section("Delete Task")
        task_id = self._get_task_id_from_user()
        
        if task_id:
            task = self.task_manager.get_task_by_id(task_id)
            if task:
                confirm = input(f"{Colors.RED}Are you sure you want to delete '{task.title}'? (y/n):{Colors.RESET} ").strip().lower()
                if confirm == 'y':
                    self.task_manager.delete_task(task_id)
                    UIFormatter.print_success("Task deleted successfully!")
                else:
                    UIFormatter.print_info("Deletion cancelled.")
            else:
                UIFormatter.print_error(f"Task with ID {task_id} not found.")

    def clear_completed_tasks(self) -> None:
        """Clear all completed tasks"""
        UIFormatter.print_section("Clear Completed Tasks")
        confirm = input(f"{Colors.RED}Delete all completed tasks? (y/n):{Colors.RESET} ").strip().lower()
        
        if confirm == 'y':
            deleted_count = self.task_manager.clear_completed_tasks()
            if deleted_count > 0:
                UIFormatter.print_success(f"Deleted {deleted_count} completed task(s)!")
            else:
                UIFormatter.print_info("No completed tasks to delete.")
        else:
            UIFormatter.print_info("Operation cancelled.")

    def exit_app(self) -> None:
        """Exit the application"""
        UIFormatter.print_info("Thank you for using Task Manager CLI. Goodbye!")
        sys.exit(0)

    def _get_task_id_from_user(self) -> Optional[int]:
        """Get and validate task ID from user input"""
        while True:
            task_id_str = input(f"{Colors.CYAN}Enter task ID:{Colors.RESET} ").strip()
            task_id = InputValidator.validate_task_id(task_id_str)
            
            if task_id is None:
                UIFormatter.print_error("Invalid task ID. Please enter a valid number.")
                continue
            
            return task_id


def main():
    """Application entry point"""
    try:
        app = TaskManagerApp()
        app.run()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Application interrupted by user.{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}An unexpected error occurred: {e}{Colors.RESET}")
        sys.exit(1)


if __name__ == '__main__':
    main()
