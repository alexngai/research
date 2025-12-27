"""Main evolving multi-agent system."""

import time
from typing import List, Dict, Any, Optional
from ..tasks.task_definition import Task
from ..tasks.task_decomposer import TaskDecomposer
from ..orchestration.orchestration_config import OrchestrationConfig
from ..orchestration.orchestration_executor import OrchestrationExecutor
from ..evaluation.performance_evaluator import PerformanceEvaluator
from ..evolution.evolutionary_optimizer import EvolutionaryOptimizer


class EvolvingMultiAgentSystem:
    """
    Main system that evolves multi-agent orchestration.

    This implements the core concept from the paper: dynamically adapting
    agent roles and orchestration strategies based on performance feedback.
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the evolving system.

        Args:
            api_key: Anthropic API key
        """
        self.api_key = api_key
        self.decomposer = TaskDecomposer(api_key)
        self.executor = OrchestrationExecutor(api_key)
        self.evaluator = PerformanceEvaluator()
        self.optimizer = EvolutionaryOptimizer()

        self.evolution_history: List[Dict[str, Any]] = []

    def evolve_and_solve(
        self,
        task: Task,
        generations: int = 5,
        population_size: int = 5,
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Evolve orchestration configurations and solve the task.

        This is the main method that implements the evolutionary approach
        from the paper.

        Args:
            task: The task to solve
            generations: Number of evolutionary generations
            population_size: Size of configuration population
            verbose: Whether to print progress

        Returns:
            Best solution and evolution statistics
        """
        if verbose:
            print(f"\n{'='*60}")
            print(f"Evolving Multi-Agent System")
            print(f"{'='*60}")
            print(f"Task: {task.description}")
            print(f"Generations: {generations}, Population: {population_size}\n")

        # Step 1: Decompose the task
        if verbose:
            print("Step 1: Decomposing task...")

        subtasks = self.decomposer.decompose(task)

        if verbose:
            print(f"  → Decomposed into {len(subtasks)} subtasks")
            for st in subtasks:
                print(f"    - {st.id}: {st.description[:60]}...")

        # Step 2: Initialize population of orchestration configurations
        if verbose:
            print("\nStep 2: Initializing population...")

        self.optimizer.population_size = population_size
        subtask_ids = [st.id for st in task.subtasks]
        population = self.optimizer.initialize_population(
            len(subtask_ids),
            subtask_ids
        )

        if verbose:
            print(f"  → Created {len(population)} configurations")

        # Step 3: Evolutionary loop
        best_config = None
        best_fitness = -1
        best_result = None

        for gen in range(generations):
            if verbose:
                print(f"\n{'─'*60}")
                print(f"Generation {gen + 1}/{generations}")
                print(f"{'─'*60}")

            fitness_scores = []
            results = []

            # Evaluate each configuration
            for i, config in enumerate(population):
                if verbose:
                    print(f"\n  Testing configuration {i+1}/{len(population)}...")
                    print(f"    Strategy: {config.strategy.value}")
                    print(f"    Communication: {config.communication_pattern}")

                # Reset task state for this run
                for st in task.subtasks:
                    st.success = False
                    st.result = None

                # Execute
                start_time = time.time()
                result = self.executor.execute(task, config)
                execution_time = time.time() - start_time

                # Evaluate
                report = self.evaluator.evaluate_execution(
                    task, result, config, execution_time
                )

                fitness = report.metrics.quality_score
                fitness_scores.append(fitness)
                results.append((result, report))

                if verbose:
                    print(f"    Quality Score: {fitness:.3f}")
                    print(f"    Success: {result['success']}")
                    print(f"    Time: {execution_time:.2f}s")

                # Track best
                if fitness > best_fitness:
                    best_fitness = fitness
                    best_config = config
                    best_result = result

            # Record generation stats
            avg_fitness = sum(fitness_scores) / len(fitness_scores)
            diversity = self.optimizer.get_diversity_score(population)

            self.evolution_history.append({
                "generation": gen + 1,
                "avg_fitness": avg_fitness,
                "best_fitness": best_fitness,
                "diversity": diversity
            })

            if verbose:
                print(f"\n  Generation Summary:")
                print(f"    Average Fitness: {avg_fitness:.3f}")
                print(f"    Best Fitness: {best_fitness:.3f}")
                print(f"    Diversity: {diversity:.3f}")

            # Evolve to next generation (unless last generation)
            if gen < generations - 1:
                if verbose:
                    print(f"\n  Evolving to next generation...")

                population = self.optimizer.evolve_generation(
                    population,
                    fitness_scores,
                    subtask_ids
                )

        # Final results
        if verbose:
            print(f"\n{'='*60}")
            print(f"Evolution Complete!")
            print(f"{'='*60}")
            print(f"Best Configuration:")
            print(f"  Strategy: {best_config.strategy.value}")
            print(f"  Quality Score: {best_fitness:.3f}")
            print(f"  Success: {best_result['success']}")
            print(f"\nAgent Assignments:")
            for assignment in best_config.agent_assignments:
                print(f"  {assignment.subtask_id} → {assignment.role_name}")

        return {
            "success": best_result["success"],
            "best_config": best_config,
            "best_result": best_result,
            "best_fitness": best_fitness,
            "evolution_history": self.evolution_history,
            "task": task
        }

    def solve_with_config(
        self,
        task: Task,
        config: OrchestrationConfig,
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Solve a task with a specific configuration (no evolution).

        Args:
            task: The task to solve
            config: The orchestration configuration to use
            verbose: Whether to print progress

        Returns:
            Execution results
        """
        # Decompose task if needed
        if not task.subtasks:
            if verbose:
                print("Decomposing task...")
            self.decomposer.decompose(task)

        # Execute
        if verbose:
            print(f"Executing with {config.strategy.value} strategy...")

        start_time = time.time()
        result = self.executor.execute(task, config)
        execution_time = time.time() - start_time

        # Evaluate
        report = self.evaluator.evaluate_execution(
            task, result, config, execution_time
        )

        if verbose:
            print(f"\nResults:")
            print(f"  Success: {result['success']}")
            print(f"  Quality Score: {report.metrics.quality_score:.3f}")
            print(f"  Execution Time: {execution_time:.2f}s")

            if report.recommendations:
                print(f"\nRecommendations:")
                for rec in report.recommendations:
                    print(f"  - {rec}")

        return {
            "success": result["success"],
            "result": result,
            "report": report,
            "execution_time": execution_time
        }

    def get_evolution_statistics(self) -> Dict[str, Any]:
        """Get statistics about the evolution process."""
        if not self.evolution_history:
            return {"error": "No evolution history available"}

        return {
            "total_generations": len(self.evolution_history),
            "final_best_fitness": self.evolution_history[-1]["best_fitness"],
            "fitness_improvement": (
                self.evolution_history[-1]["best_fitness"] -
                self.evolution_history[0]["best_fitness"]
            ),
            "avg_diversity": sum(
                gen["diversity"] for gen in self.evolution_history
            ) / len(self.evolution_history),
            "history": self.evolution_history
        }
