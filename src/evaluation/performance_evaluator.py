"""Performance evaluation and feedback system."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
from datetime import datetime
import json


@dataclass
class ExecutionMetrics:
    """Metrics for a single execution."""
    success: bool
    execution_time: float
    num_subtasks: int
    num_successful_subtasks: int
    num_agent_interactions: int
    configuration_id: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    error_messages: List[str] = field(default_factory=list)
    quality_score: float = 0.0  # 0-1 scale

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "success": self.success,
            "execution_time": self.execution_time,
            "num_subtasks": self.num_subtasks,
            "num_successful_subtasks": self.num_successful_subtasks,
            "num_agent_interactions": self.num_agent_interactions,
            "configuration_id": self.configuration_id,
            "timestamp": self.timestamp,
            "error_messages": self.error_messages,
            "quality_score": self.quality_score
        }


@dataclass
class PerformanceReport:
    """Comprehensive performance report."""
    metrics: ExecutionMetrics
    task_description: str
    configuration_summary: Dict[str, Any]
    agent_performance: Dict[str, Any] = field(default_factory=dict)
    recommendations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "metrics": self.metrics.to_dict(),
            "task_description": self.task_description,
            "configuration_summary": self.configuration_summary,
            "agent_performance": self.agent_performance,
            "recommendations": self.recommendations
        }

    def to_json(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2)


class PerformanceEvaluator:
    """Evaluates multi-agent system performance."""

    def __init__(self):
        """Initialize the evaluator."""
        self.execution_history: List[ExecutionMetrics] = []

    def evaluate_execution(
        self,
        task: Any,
        result: Dict[str, Any],
        config: Any,
        execution_time: float
    ) -> PerformanceReport:
        """
        Evaluate a single execution.

        Args:
            task: The task that was executed
            result: The execution result
            config: The orchestration configuration used
            execution_time: Time taken to execute

        Returns:
            Performance report
        """
        # Calculate metrics
        num_subtasks = len(task.subtasks)
        num_successful = sum(1 for st in task.subtasks if st.success)
        success = result.get("success", False)

        # Calculate quality score
        quality_score = self._calculate_quality_score(task, result)

        metrics = ExecutionMetrics(
            success=success,
            execution_time=execution_time,
            num_subtasks=num_subtasks,
            num_successful_subtasks=num_successful,
            num_agent_interactions=result.get("num_interactions", 0),
            configuration_id=str(id(config)),
            error_messages=result.get("errors", []),
            quality_score=quality_score
        )

        # Store in history
        self.execution_history.append(metrics)

        # Generate recommendations
        recommendations = self._generate_recommendations(metrics, config)

        # Create report
        report = PerformanceReport(
            metrics=metrics,
            task_description=task.description,
            configuration_summary=config.to_dict(),
            agent_performance=self._analyze_agent_performance(result),
            recommendations=recommendations
        )

        return report

    def _calculate_quality_score(self, task: Any, result: Dict[str, Any]) -> float:
        """Calculate quality score based on various factors."""
        score = 0.0

        # Task completion (40%)
        if result.get("success", False):
            score += 0.4

        # Subtask success rate (30%)
        if task.subtasks:
            success_rate = sum(1 for st in task.subtasks if st.success) / len(task.subtasks)
            score += 0.3 * success_rate

        # No errors (20%)
        if not result.get("errors", []):
            score += 0.2

        # Efficiency (10%) - based on number of iterations
        max_iterations = 10
        actual_iterations = result.get("num_interactions", max_iterations)
        efficiency = max(0, 1 - (actual_iterations / max_iterations))
        score += 0.1 * efficiency

        return min(1.0, score)

    def _analyze_agent_performance(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze individual agent performance."""
        agent_stats = result.get("agent_stats", {})

        performance = {}
        for agent_role, stats in agent_stats.items():
            performance[agent_role] = {
                "tasks_completed": stats.get("tasks_completed", 0),
                "success_rate": stats.get("success_rate", 0.0),
                "avg_time": stats.get("avg_time", 0.0)
            }

        return performance

    def _generate_recommendations(
        self,
        metrics: ExecutionMetrics,
        config: Any
    ) -> List[str]:
        """Generate recommendations for improvement."""
        recommendations = []

        # Low success rate
        if metrics.num_subtasks > 0:
            success_rate = metrics.num_successful_subtasks / metrics.num_subtasks
            if success_rate < 0.5:
                recommendations.append(
                    "Consider increasing max_iterations or enabling collaboration"
                )
                recommendations.append(
                    "Review agent role assignments for failed subtasks"
                )

        # Low quality score
        if metrics.quality_score < 0.6:
            recommendations.append(
                "Try different orchestration strategy (e.g., collaborative vs sequential)"
            )

        # Many errors
        if len(metrics.error_messages) > 3:
            recommendations.append(
                "Add error handling and validation agents to the workflow"
            )

        # High execution time
        if metrics.execution_time > 60:  # More than 60 seconds
            recommendations.append(
                "Consider parallel execution strategy for independent subtasks"
            )

        return recommendations

    def compare_configurations(
        self,
        config_id_1: str,
        config_id_2: str
    ) -> Dict[str, Any]:
        """
        Compare performance of two configurations.

        Args:
            config_id_1: First configuration ID
            config_id_2: Second configuration ID

        Returns:
            Comparison results
        """
        metrics_1 = [m for m in self.execution_history if m.configuration_id == config_id_1]
        metrics_2 = [m for m in self.execution_history if m.configuration_id == config_id_2]

        if not metrics_1 or not metrics_2:
            return {"error": "Insufficient data for comparison"}

        avg_quality_1 = sum(m.quality_score for m in metrics_1) / len(metrics_1)
        avg_quality_2 = sum(m.quality_score for m in metrics_2) / len(metrics_2)

        avg_time_1 = sum(m.execution_time for m in metrics_1) / len(metrics_1)
        avg_time_2 = sum(m.execution_time for m in metrics_2) / len(metrics_2)

        return {
            "config_1": {
                "avg_quality": avg_quality_1,
                "avg_time": avg_time_1,
                "num_executions": len(metrics_1)
            },
            "config_2": {
                "avg_quality": avg_quality_2,
                "avg_time": avg_time_2,
                "num_executions": len(metrics_2)
            },
            "winner": config_id_1 if avg_quality_1 > avg_quality_2 else config_id_2
        }

    def get_best_configuration(self) -> Optional[str]:
        """Get the configuration ID with the best average performance."""
        if not self.execution_history:
            return None

        # Group by configuration
        config_scores: Dict[str, List[float]] = {}
        for metrics in self.execution_history:
            if metrics.configuration_id not in config_scores:
                config_scores[metrics.configuration_id] = []
            config_scores[metrics.configuration_id].append(metrics.quality_score)

        # Calculate averages
        avg_scores = {
            config_id: sum(scores) / len(scores)
            for config_id, scores in config_scores.items()
        }

        # Return best
        return max(avg_scores.items(), key=lambda x: x[1])[0]
