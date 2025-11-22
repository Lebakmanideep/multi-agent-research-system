"""
Tasks module - Contains task definitions for the multi-agent system
"""

from .research_tasks import (
    create_research_task,
    create_writing_task,
    create_review_task
)

__all__ = [
    "create_research_task",
    "create_writing_task",
    "create_review_task"
]

