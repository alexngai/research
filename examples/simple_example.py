"""Simple example demonstrating basic functionality."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.orchestration.evolving_system import EvolvingMultiAgentSystem
from src.tasks.task_definition import Task
from src.orchestration.orchestration_config import (
    OrchestrationConfig,
    OrchestrationStrategy
)


def main():
    """Run a simple example."""

    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY not set")
        return

    # Simple task
    task = Task(
        description="Design and implement a simple calculator class in Python with add, subtract, multiply, and divide methods. Include error handling for division by zero.",
        domain="software_development",
        complexity="simple"
    )

    print("\nSimple Example: Calculator Implementation\n")
    print("="*60)

    # Create system
    system = EvolvingMultiAgentSystem()

    # Option 1: Evolve the solution
    print("\nOption 1: Evolving orchestration (2 generations)...")
    print("-"*60)

    result1 = system.evolve_and_solve(
        task=task,
        generations=2,
        population_size=3,
        verbose=True
    )

    print(f"\nEvolved solution quality: {result1['best_fitness']:.3f}")

    # Option 2: Use a fixed configuration
    print("\n\nOption 2: Using fixed sequential configuration...")
    print("-"*60)

    # Reset task
    task2 = Task(
        description="Design and implement a simple calculator class in Python with add, subtract, multiply, and divide methods. Include error handling for division by zero.",
        domain="software_development",
        complexity="simple"
    )

    config = OrchestrationConfig(
        strategy=OrchestrationStrategy.SEQUENTIAL,
        communication_pattern="direct",
        max_iterations=3,
        collaboration_enabled=True
    )

    result2 = system.solve_with_config(
        task=task2,
        config=config,
        verbose=True
    )

    print(f"\nFixed configuration quality: {result2['report'].metrics.quality_score:.3f}")

    print("\n" + "="*60)
    print("Comparison:")
    print(f"  Evolved approach:   {result1['best_fitness']:.3f}")
    print(f"  Fixed approach:     {result2['report'].metrics.quality_score:.3f}")
    print(f"  Improvement:        {(result1['best_fitness'] - result2['report'].metrics.quality_score):.3f}")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
