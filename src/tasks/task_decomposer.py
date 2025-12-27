"""Task decomposition using agent-based analysis."""

import json
from typing import List
from .task_definition import Task, SubTask
from ..agents.base_agent import Agent, AgentRole


class TaskDecomposer:
    """Decomposes complex tasks into subtasks using an LLM agent."""

    def __init__(self, api_key: str = None):
        """Initialize the task decomposer."""
        self.decomposer_role = AgentRole(
            name="TaskDecomposer",
            description="Breaks down complex tasks into subtasks",
            system_prompt="""You are a task decomposition specialist. Your role is to analyze complex tasks and break them down into manageable subtasks.

For each task, you should:
1. Understand the requirements and complexity
2. Identify logical subtasks
3. Determine dependencies between subtasks
4. Suggest appropriate agent roles for each subtask

Provide your response as a JSON object with this structure:
{
  "subtasks": [
    {
      "id": "subtask_1",
      "description": "Clear description of subtask",
      "suggested_role": "role_name",
      "dependencies": []
    },
    ...
  ]
}

Available roles: architect, developer, reviewer, tester, planner, researcher, optimizer, coordinator""",
            specialization="decomposition",
            temperature=0.6
        )
        self.agent = Agent(self.decomposer_role, api_key)

    def decompose(self, task: Task) -> List[SubTask]:
        """
        Decompose a task into subtasks.

        Args:
            task: The task to decompose

        Returns:
            List of subtasks
        """
        prompt = f"""
Decompose the following task into subtasks:

Task: {task.description}
Domain: {task.domain}
Complexity: {task.complexity}

Additional Context:
{json.dumps(task.context, indent=2) if task.context else "None"}

Provide a detailed decomposition with appropriate agent role assignments and dependencies.
"""

        response = self.agent.execute(prompt)

        # Parse the response
        subtasks = self._parse_decomposition(response)

        # Add subtasks to the task
        for subtask in subtasks:
            task.add_subtask(subtask)

        return subtasks

    def _parse_decomposition(self, response: str) -> List[SubTask]:
        """Parse the LLM response into SubTask objects."""
        # Extract JSON from response
        try:
            # Try to find JSON in the response
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1

            if start_idx != -1 and end_idx > start_idx:
                json_str = response[start_idx:end_idx]
                data = json.loads(json_str)

                subtasks = []
                for i, st_data in enumerate(data.get("subtasks", [])):
                    subtask = SubTask(
                        id=st_data.get("id", f"subtask_{i+1}"),
                        description=st_data["description"],
                        assigned_agent_role=st_data.get("suggested_role"),
                        dependencies=st_data.get("dependencies", [])
                    )
                    subtasks.append(subtask)

                return subtasks
            else:
                # Fallback: create a single subtask
                return [SubTask(
                    id="subtask_1",
                    description=response[:500],  # Truncate if too long
                    assigned_agent_role="developer"
                )]

        except json.JSONDecodeError:
            # Fallback: create a single subtask from the response
            return [SubTask(
                id="subtask_1",
                description=response[:500],
                assigned_agent_role="developer"
            )]

    def refine_decomposition(self, task: Task, feedback: str) -> List[SubTask]:
        """
        Refine the task decomposition based on feedback.

        Args:
            task: The task with existing subtasks
            feedback: Feedback on the current decomposition

        Returns:
            Updated list of subtasks
        """
        current_decomposition = json.dumps(
            [st.to_dict() for st in task.subtasks],
            indent=2
        )

        prompt = f"""
Refine the following task decomposition based on feedback:

Original Task: {task.description}

Current Decomposition:
{current_decomposition}

Feedback:
{feedback}

Provide an improved decomposition addressing the feedback.
"""

        response = self.agent.execute(prompt)
        new_subtasks = self._parse_decomposition(response)

        # Replace existing subtasks
        task.subtasks = new_subtasks

        return new_subtasks
