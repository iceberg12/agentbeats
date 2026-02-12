#!/usr/bin/env python3
"""
Example 2: Intermediate AgentBeats Agent with State Management
==============================================================
This task manager agent demonstrates:
- Multiple related tools
- Stateful operations (storing and retrieving data)
- Complex data structures
- Error handling
- List and dictionary operations
"""

import agentbeats as ab
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Create the agent instance with required parameters
agent = ab.BeatsAgent(
    name="Task Manager Agent",
    agent_host="0.0.0.0",
    agent_port=8002,
    model_type="openai",  # or "openrouter"
    model_name=os.getenv("MODEL_NAME", "gpt-4o-mini")
)

# In-memory task storage (in production, you'd use a database)
tasks_db = []
task_id_counter = 1

@agent.tool()
def create_task(title: str, priority: str = "medium", due_in_days: int = 7) -> Dict:
    """Create a new task with title, priority, and deadline.

    Args:
        title: The task title/description
        priority: Task priority (low, medium, high)
        due_in_days: Number of days until the task is due

    Returns:
        The created task object with id, title, status, priority, and deadline
    """
    global task_id_counter

    if priority not in ["low", "medium", "high"]:
        return {"error": "Priority must be 'low', 'medium', or 'high'"}

    task = {
        "id": task_id_counter,
        "title": title,
        "status": "pending",
        "priority": priority,
        "created_at": datetime.now().isoformat(),
        "due_date": (datetime.now() + timedelta(days=due_in_days)).isoformat(),
        "completed_at": None
    }

    tasks_db.append(task)
    task_id_counter += 1

    return {
        "success": True,
        "message": f"Task #{task['id']} created successfully",
        "task": task
    }

@agent.tool()
def list_tasks(status_filter: Optional[str] = None, priority_filter: Optional[str] = None) -> Dict:
    """List all tasks, optionally filtered by status or priority.

    Args:
        status_filter: Filter by status (pending, in_progress, completed)
        priority_filter: Filter by priority (low, medium, high)

    Returns:
        Dictionary containing the list of matching tasks
    """
    filtered_tasks = tasks_db.copy()

    if status_filter:
        filtered_tasks = [t for t in filtered_tasks if t["status"] == status_filter]

    if priority_filter:
        filtered_tasks = [t for t in filtered_tasks if t["priority"] == priority_filter]

    return {
        "count": len(filtered_tasks),
        "tasks": filtered_tasks
    }

@agent.tool()
def update_task_status(task_id: int, new_status: str) -> Dict:
    """Update the status of a task.

    Args:
        task_id: The ID of the task to update
        new_status: New status (pending, in_progress, completed)

    Returns:
        Success message and updated task
    """
    if new_status not in ["pending", "in_progress", "completed"]:
        return {"error": "Status must be 'pending', 'in_progress', or 'completed'"}

    for task in tasks_db:
        if task["id"] == task_id:
            task["status"] = new_status
            if new_status == "completed":
                task["completed_at"] = datetime.now().isoformat()
            return {
                "success": True,
                "message": f"Task #{task_id} status updated to '{new_status}'",
                "task": task
            }

    return {"error": f"Task #{task_id} not found"}

@agent.tool()
def delete_task(task_id: int) -> Dict:
    """Delete a task by its ID.

    Args:
        task_id: The ID of the task to delete

    Returns:
        Success message or error
    """
    for i, task in enumerate(tasks_db):
        if task["id"] == task_id:
            deleted_task = tasks_db.pop(i)
            return {
                "success": True,
                "message": f"Task #{task_id} deleted successfully",
                "deleted_task": deleted_task
            }

    return {"error": f"Task #{task_id} not found"}

@agent.tool()
def get_task_statistics() -> Dict:
    """Get statistics about all tasks.

    Returns:
        Dictionary with various task statistics
    """
    total_tasks = len(tasks_db)
    if total_tasks == 0:
        return {
            "message": "No tasks yet! Create some tasks to see statistics.",
            "total": 0
        }

    completed = len([t for t in tasks_db if t["status"] == "completed"])
    in_progress = len([t for t in tasks_db if t["status"] == "in_progress"])
    pending = len([t for t in tasks_db if t["status"] == "pending"])

    # Priority breakdown
    high_priority = len([t for t in tasks_db if t["priority"] == "high"])
    medium_priority = len([t for t in tasks_db if t["priority"] == "medium"])
    low_priority = len([t for t in tasks_db if t["priority"] == "low"])

    # Overdue tasks
    now = datetime.now()
    overdue = len([
        t for t in tasks_db
        if t["status"] != "completed" and datetime.fromisoformat(t["due_date"]) < now
    ])

    completion_rate = (completed / total_tasks * 100) if total_tasks > 0 else 0

    return {
        "total_tasks": total_tasks,
        "by_status": {
            "completed": completed,
            "in_progress": in_progress,
            "pending": pending
        },
        "by_priority": {
            "high": high_priority,
            "medium": medium_priority,
            "low": low_priority
        },
        "overdue_tasks": overdue,
        "completion_rate": f"{completion_rate:.1f}%"
    }

@agent.tool()
def search_tasks(keyword: str) -> Dict:
    """Search tasks by keyword in title.

    Args:
        keyword: Keyword to search for in task titles

    Returns:
        List of matching tasks
    """
    matching_tasks = [
        task for task in tasks_db
        if keyword.lower() in task["title"].lower()
    ]

    return {
        "keyword": keyword,
        "count": len(matching_tasks),
        "tasks": matching_tasks
    }

if __name__ == "__main__":
    # Load the agent card configuration
    agent.load_agent_card("agent_card.toml")

    # Start the agent server
    print("🚀 Starting Task Manager Agent on http://localhost:8002")
    print("📝 Try asking: 'Create a task to write documentation'")
    print("📊 Or: 'Show me my task statistics'")
    agent.run()
