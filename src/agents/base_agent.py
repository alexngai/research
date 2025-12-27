"""Base agent class using Claude API."""

import os
from typing import Dict, Any, Optional, List
from anthropic import Anthropic
from dataclasses import dataclass


@dataclass
class AgentRole:
    """Defines an agent's role and capabilities."""
    name: str
    description: str
    system_prompt: str
    specialization: str
    temperature: float = 0.7

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "name": self.name,
            "description": self.description,
            "system_prompt": self.system_prompt,
            "specialization": self.specialization,
            "temperature": self.temperature
        }


class Agent:
    """Base agent class powered by Claude."""

    def __init__(self, role: AgentRole, api_key: Optional[str] = None):
        """
        Initialize agent with a role.

        Args:
            role: The agent's role definition
            api_key: Anthropic API key (or use ANTHROPIC_API_KEY env var)
        """
        self.role = role
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY must be set")

        self.client = Anthropic(api_key=self.api_key)
        self.conversation_history: List[Dict[str, str]] = []

    def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Execute a task using Claude.

        Args:
            task: The task description
            context: Additional context for the task

        Returns:
            The agent's response
        """
        # Build the prompt with context
        prompt = self._build_prompt(task, context)

        # Call Claude API
        message = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            temperature=self.role.temperature,
            system=self.role.system_prompt,
            messages=[{"role": "user", "content": prompt}]
        )

        response = message.content[0].text

        # Store in conversation history
        self.conversation_history.append({
            "task": task,
            "context": str(context),
            "response": response
        })

        return response

    def _build_prompt(self, task: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Build the prompt with task and context."""
        prompt_parts = [f"Task: {task}"]

        if context:
            prompt_parts.append("\nContext:")
            for key, value in context.items():
                prompt_parts.append(f"- {key}: {value}")

        return "\n".join(prompt_parts)

    def collaborate(self, other_agent: 'Agent', message: str) -> str:
        """
        Collaborate with another agent.

        Args:
            other_agent: The agent to collaborate with
            message: The message to send

        Returns:
            The other agent's response
        """
        context = {
            "from_agent": self.role.name,
            "collaboration_message": message
        }
        return other_agent.execute(message, context)

    def introspect(self, task_result: str) -> Dict[str, Any]:
        """
        Analyze own performance on a task.

        Args:
            task_result: The result of the task

        Returns:
            Self-assessment metrics
        """
        introspection_prompt = f"""
Analyze your performance on this task result:
{task_result}

Provide a self-assessment in the following format:
- Success: [yes/no]
- Confidence: [0-100]
- Issues encountered: [list any problems]
- Suggestions for improvement: [recommendations]
"""

        assessment = self.execute(introspection_prompt)

        # Parse the assessment (simplified)
        return {
            "assessment": assessment,
            "role": self.role.name
        }

    def reset_history(self):
        """Reset conversation history."""
        self.conversation_history = []
