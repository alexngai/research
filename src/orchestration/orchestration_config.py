"""Orchestration configuration and strategies."""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from enum import Enum
import json


class OrchestrationStrategy(Enum):
    """Types of orchestration strategies."""
    SEQUENTIAL = "sequential"  # Agents work one after another
    PARALLEL = "parallel"  # Agents work simultaneously
    HIERARCHICAL = "hierarchical"  # Tree-like delegation
    COLLABORATIVE = "collaborative"  # Agents discuss and iterate
    HYBRID = "hybrid"  # Mixed approach


@dataclass
class AgentAssignment:
    """Assignment of a role to a subtask."""
    role_name: str
    subtask_id: str
    priority: int = 1

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "role_name": self.role_name,
            "subtask_id": self.subtask_id,
            "priority": self.priority
        }


@dataclass
class OrchestrationConfig:
    """Configuration for multi-agent orchestration."""
    strategy: OrchestrationStrategy
    agent_assignments: List[AgentAssignment] = field(default_factory=list)
    communication_pattern: str = "direct"  # direct, broadcast, hierarchical
    max_iterations: int = 3
    collaboration_enabled: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "strategy": self.strategy.value,
            "agent_assignments": [a.to_dict() for a in self.agent_assignments],
            "communication_pattern": self.communication_pattern,
            "max_iterations": self.max_iterations,
            "collaboration_enabled": self.collaboration_enabled,
            "metadata": self.metadata
        }

    def to_json(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'OrchestrationConfig':
        """Create from dictionary."""
        return cls(
            strategy=OrchestrationStrategy(data["strategy"]),
            agent_assignments=[
                AgentAssignment(**a) for a in data.get("agent_assignments", [])
            ],
            communication_pattern=data.get("communication_pattern", "direct"),
            max_iterations=data.get("max_iterations", 3),
            collaboration_enabled=data.get("collaboration_enabled", True),
            metadata=data.get("metadata", {})
        )

    def add_assignment(self, role_name: str, subtask_id: str, priority: int = 1):
        """Add an agent assignment."""
        self.agent_assignments.append(
            AgentAssignment(role_name, subtask_id, priority)
        )

    def get_assignment_for_subtask(self, subtask_id: str) -> Optional[str]:
        """Get the role assigned to a subtask."""
        for assignment in self.agent_assignments:
            if assignment.subtask_id == subtask_id:
                return assignment.role_name
        return None

    def clone(self) -> 'OrchestrationConfig':
        """Create a copy of this configuration."""
        return OrchestrationConfig.from_dict(self.to_dict())


def create_default_config(strategy: OrchestrationStrategy = OrchestrationStrategy.SEQUENTIAL) -> OrchestrationConfig:
    """Create a default orchestration configuration."""
    return OrchestrationConfig(
        strategy=strategy,
        communication_pattern="direct",
        max_iterations=3,
        collaboration_enabled=True
    )
