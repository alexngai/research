"""Task definition and management for multi-agent system."""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from enum import Enum


class TaskDomain(Enum):
    """Task domain categories."""
    SOFTWARE_DEVELOPMENT = "software_development"
    MATHEMATICAL_REASONING = "mathematical_reasoning"
    PROBLEM_SOLVING = "problem_solving"
    DATA_ANALYSIS = "data_analysis"
    GENERAL = "general"


class TaskComplexity(Enum):
    """Task complexity levels."""
    SIMPLE = "simple"
    MODERATE = "moderate"
    COMPLEX = "complex"


@dataclass
class SubTask:
    """Represents a subtask in hierarchical decomposition."""
    id: str
    description: str
    assigned_agent_role: Optional[str] = None
    dependencies: List[str] = field(default_factory=list)
    result: Optional[str] = None
    success: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "description": self.description,
            "assigned_agent_role": self.assigned_agent_role,
            "dependencies": self.dependencies,
            "result": self.result,
            "success": self.success
        }


@dataclass
class Task:
    """Main task definition."""
    description: str
    domain: str = TaskDomain.GENERAL.value
    complexity: str = TaskComplexity.MODERATE.value
    context: Dict[str, Any] = field(default_factory=dict)
    subtasks: List[SubTask] = field(default_factory=list)
    expected_output: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "description": self.description,
            "domain": self.domain,
            "complexity": self.complexity,
            "context": self.context,
            "subtasks": [st.to_dict() for st in self.subtasks],
            "expected_output": self.expected_output
        }

    def add_subtask(self, subtask: SubTask):
        """Add a subtask to the task."""
        self.subtasks.append(subtask)

    def get_ready_subtasks(self) -> List[SubTask]:
        """Get subtasks whose dependencies are completed."""
        completed_ids = {st.id for st in self.subtasks if st.success}
        return [
            st for st in self.subtasks
            if not st.success and all(dep in completed_ids for dep in st.dependencies)
        ]
