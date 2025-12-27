"""Executes multi-agent orchestration based on configuration."""

import time
from typing import Dict, Any, List, Optional
from ..tasks.task_definition import Task, SubTask
from ..orchestration.orchestration_config import OrchestrationConfig, OrchestrationStrategy
from ..agents.base_agent import Agent
from ..agents.agent_roles import get_role


class OrchestrationExecutor:
    """Executes tasks using multi-agent orchestration."""

    def __init__(self, api_key: Optional[str] = None):
        """Initialize the executor."""
        self.api_key = api_key
        self.agents: Dict[str, Agent] = {}
        self.execution_log: List[Dict[str, Any]] = []

    def execute(
        self,
        task: Task,
        config: OrchestrationConfig
    ) -> Dict[str, Any]:
        """
        Execute a task using the given orchestration configuration.

        Args:
            task: The task to execute
            config: The orchestration configuration

        Returns:
            Execution results
        """
        start_time = time.time()
        self.execution_log = []

        # Initialize agents for assigned roles
        self._initialize_agents(config)

        # Execute based on strategy
        if config.strategy == OrchestrationStrategy.SEQUENTIAL:
            result = self._execute_sequential(task, config)
        elif config.strategy == OrchestrationStrategy.PARALLEL:
            result = self._execute_parallel(task, config)
        elif config.strategy == OrchestrationStrategy.HIERARCHICAL:
            result = self._execute_hierarchical(task, config)
        elif config.strategy == OrchestrationStrategy.COLLABORATIVE:
            result = self._execute_collaborative(task, config)
        else:
            result = self._execute_hybrid(task, config)

        execution_time = time.time() - start_time

        # Collect statistics
        result["execution_time"] = execution_time
        result["num_interactions"] = len(self.execution_log)
        result["agent_stats"] = self._collect_agent_stats()

        return result

    def _initialize_agents(self, config: OrchestrationConfig):
        """Initialize agents for roles in the configuration."""
        self.agents = {}

        # Get unique roles
        roles = set(assignment.role_name for assignment in config.agent_assignments)

        for role_name in roles:
            if role_name not in self.agents:
                role = get_role(role_name)
                self.agents[role_name] = Agent(role, self.api_key)

    def _execute_sequential(
        self,
        task: Task,
        config: OrchestrationConfig
    ) -> Dict[str, Any]:
        """Execute subtasks sequentially."""
        results = []
        errors = []

        # Process subtasks in order, respecting dependencies
        remaining_subtasks = task.subtasks.copy()

        while remaining_subtasks:
            # Get subtasks ready to execute
            ready = [
                st for st in remaining_subtasks
                if all(
                    dep_id in [s.id for s in task.subtasks if s.success]
                    for dep_id in st.dependencies
                )
            ]

            if not ready:
                # No ready tasks but still remaining - circular dependency
                errors.append("Circular dependency detected in subtasks")
                break

            # Execute first ready subtask
            subtask = ready[0]
            role_name = config.get_assignment_for_subtask(subtask.id)

            if role_name and role_name in self.agents:
                try:
                    result = self._execute_subtask(subtask, self.agents[role_name], task)
                    subtask.result = result
                    subtask.success = True
                    results.append({
                        "subtask_id": subtask.id,
                        "result": result,
                        "success": True
                    })
                except Exception as e:
                    errors.append(f"Error in {subtask.id}: {str(e)}")
                    subtask.success = False
                    results.append({
                        "subtask_id": subtask.id,
                        "error": str(e),
                        "success": False
                    })
            else:
                errors.append(f"No agent assigned for subtask {subtask.id}")

            remaining_subtasks.remove(subtask)

        return {
            "success": len(errors) == 0,
            "results": results,
            "errors": errors
        }

    def _execute_parallel(
        self,
        task: Task,
        config: OrchestrationConfig
    ) -> Dict[str, Any]:
        """Execute independent subtasks in parallel (simulated)."""
        # Note: True parallelism would require async/threading
        # This is a simulated parallel execution
        results = []
        errors = []

        # Group subtasks by dependency level
        levels = self._compute_dependency_levels(task.subtasks)

        for level_tasks in levels:
            # Execute all tasks at this level
            for subtask in level_tasks:
                role_name = config.get_assignment_for_subtask(subtask.id)

                if role_name and role_name in self.agents:
                    try:
                        result = self._execute_subtask(subtask, self.agents[role_name], task)
                        subtask.result = result
                        subtask.success = True
                        results.append({
                            "subtask_id": subtask.id,
                            "result": result,
                            "success": True
                        })
                    except Exception as e:
                        errors.append(f"Error in {subtask.id}: {str(e)}")
                        subtask.success = False

        return {
            "success": len(errors) == 0,
            "results": results,
            "errors": errors
        }

    def _execute_hierarchical(
        self,
        task: Task,
        config: OrchestrationConfig
    ) -> Dict[str, Any]:
        """Execute with hierarchical coordination."""
        # Use a coordinator agent to manage workflow
        coordinator_role = get_role("coordinator")
        coordinator = Agent(coordinator_role, self.api_key)

        results = []
        errors = []

        # Coordinator plans execution
        plan_prompt = f"""
As coordinator, plan the execution of these subtasks:

{chr(10).join(f"- {st.id}: {st.description}" for st in task.subtasks)}

Available agents: {list(self.agents.keys())}

Provide execution order and coordination strategy.
"""

        coordination_plan = coordinator.execute(plan_prompt)
        self.execution_log.append({
            "agent": "coordinator",
            "action": "planning",
            "result": coordination_plan
        })

        # Execute subtasks with coordination
        for subtask in task.subtasks:
            role_name = config.get_assignment_for_subtask(subtask.id)

            if role_name and role_name in self.agents:
                try:
                    # Get coordination guidance
                    guidance = coordinator.execute(
                        f"Provide guidance for: {subtask.description}"
                    )

                    # Execute with guidance
                    context = {
                        "coordination_guidance": guidance,
                        "overall_task": task.description
                    }
                    result = self._execute_subtask(subtask, self.agents[role_name], task, context)
                    subtask.result = result
                    subtask.success = True
                    results.append({
                        "subtask_id": subtask.id,
                        "result": result,
                        "success": True
                    })
                except Exception as e:
                    errors.append(f"Error in {subtask.id}: {str(e)}")

        return {
            "success": len(errors) == 0,
            "results": results,
            "errors": errors
        }

    def _execute_collaborative(
        self,
        task: Task,
        config: OrchestrationConfig
    ) -> Dict[str, Any]:
        """Execute with agent collaboration and iteration."""
        results = []
        errors = []

        for subtask in task.subtasks:
            role_name = config.get_assignment_for_subtask(subtask.id)

            if not role_name or role_name not in self.agents:
                errors.append(f"No agent for {subtask.id}")
                continue

            primary_agent = self.agents[role_name]

            # Execute with collaboration
            try:
                # Primary agent attempts the task
                result = self._execute_subtask(subtask, primary_agent, task)

                # If collaboration enabled, get feedback from other agents
                if config.collaboration_enabled:
                    for iteration in range(config.max_iterations - 1):
                        # Get feedback from a reviewer if available
                        if "reviewer" in self.agents:
                            feedback = self.agents["reviewer"].execute(
                                f"Review this solution: {result}",
                                {"subtask": subtask.description}
                            )

                            # Refine based on feedback
                            result = primary_agent.execute(
                                f"Refine your solution based on feedback: {feedback}",
                                {"previous_solution": result}
                            )

                            self.execution_log.append({
                                "agent": "reviewer",
                                "subtask": subtask.id,
                                "iteration": iteration,
                                "feedback": feedback
                            })

                subtask.result = result
                subtask.success = True
                results.append({
                    "subtask_id": subtask.id,
                    "result": result,
                    "success": True
                })

            except Exception as e:
                errors.append(f"Error in {subtask.id}: {str(e)}")

        return {
            "success": len(errors) == 0,
            "results": results,
            "errors": errors
        }

    def _execute_hybrid(
        self,
        task: Task,
        config: OrchestrationConfig
    ) -> Dict[str, Any]:
        """Execute with hybrid approach."""
        # Combine sequential and collaborative approaches
        return self._execute_collaborative(task, config)

    def _execute_subtask(
        self,
        subtask: SubTask,
        agent: Agent,
        task: Task,
        additional_context: Optional[Dict[str, Any]] = None
    ) -> str:
        """Execute a single subtask with an agent."""
        context = {
            "main_task": task.description,
            "subtask": subtask.description,
            "dependencies": subtask.dependencies
        }

        if additional_context:
            context.update(additional_context)

        # Collect results from dependencies
        if subtask.dependencies:
            dep_results = {}
            for dep_id in subtask.dependencies:
                for st in task.subtasks:
                    if st.id == dep_id and st.result:
                        dep_results[dep_id] = st.result
            if dep_results:
                context["dependency_results"] = dep_results

        result = agent.execute(subtask.description, context)

        self.execution_log.append({
            "agent": agent.role.name,
            "subtask": subtask.id,
            "result": result[:200]  # Truncate for logging
        })

        return result

    def _compute_dependency_levels(
        self,
        subtasks: List[SubTask]
    ) -> List[List[SubTask]]:
        """Compute dependency levels for parallel execution."""
        levels = []
        remaining = subtasks.copy()
        completed_ids = set()

        while remaining:
            # Find tasks with no unmet dependencies
            current_level = [
                st for st in remaining
                if all(dep in completed_ids for dep in st.dependencies)
            ]

            if not current_level:
                # Circular dependency
                break

            levels.append(current_level)
            completed_ids.update(st.id for st in current_level)

            for st in current_level:
                remaining.remove(st)

        return levels

    def _collect_agent_stats(self) -> Dict[str, Any]:
        """Collect statistics about agent performance."""
        stats = {}

        for role_name, agent in self.agents.items():
            role_logs = [
                log for log in self.execution_log
                if log.get("agent") == role_name
            ]

            stats[role_name] = {
                "tasks_completed": len(role_logs),
                "success_rate": 1.0,  # Simplified
                "avg_time": 0.0  # Would need timing data
            }

        return stats
