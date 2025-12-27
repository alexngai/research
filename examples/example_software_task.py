"""Example: Evolving multi-agent system for software development task."""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.orchestration.evolving_system import EvolvingMultiAgentSystem
from src.tasks.task_definition import Task, TaskDomain, TaskComplexity


def main():
    """Run an example software development task."""

    # Check API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("Set it with: export ANTHROPIC_API_KEY='your-key-here'")
        return

    # Define a software development task
    task = Task(
        description="""
        Create a Python web scraper that:
        1. Scrapes product information from a sample e-commerce site
        2. Handles pagination and multiple pages
        3. Implements error handling and retry logic
        4. Saves data to a CSV file
        5. Includes unit tests for core functionality
        """,
        domain=TaskDomain.SOFTWARE_DEVELOPMENT.value,
        complexity=TaskComplexity.COMPLEX.value,
        context={
            "programming_language": "Python",
            "libraries": ["requests", "beautifulsoup4", "csv"],
            "requirements": [
                "Handle network errors gracefully",
                "Follow rate limiting best practices",
                "Write clean, documented code"
            ]
        }
    )

    print("\n" + "="*70)
    print("Example: Evolving Multi-Agent System for Software Development")
    print("="*70)
    print("\nThis example demonstrates the evolutionary orchestration approach")
    print("from the paper 'Multi-Agent Collaboration via Evolving Orchestration'")
    print("\nThe system will:")
    print("  1. Decompose the task into subtasks")
    print("  2. Initialize multiple orchestration configurations")
    print("  3. Evolve the configurations over multiple generations")
    print("  4. Find the optimal agent roles and collaboration strategy")
    print("\n" + "="*70)

    # Create the evolving system
    system = EvolvingMultiAgentSystem()

    # Evolve and solve the task
    result = system.evolve_and_solve(
        task=task,
        generations=3,  # Use fewer generations for quick demo
        population_size=4,  # Smaller population for demo
        verbose=True
    )

    # Print final summary
    print("\n" + "="*70)
    print("FINAL SUMMARY")
    print("="*70)

    print(f"\nTask Success: {result['success']}")
    print(f"Best Quality Score: {result['best_fitness']:.3f}")

    print("\nBest Configuration:")
    config = result['best_config']
    print(f"  Strategy: {config.strategy.value}")
    print(f"  Communication: {config.communication_pattern}")
    print(f"  Max Iterations: {config.max_iterations}")
    print(f"  Collaboration: {config.collaboration_enabled}")

    print("\nSubtask Results:")
    for i, subtask in enumerate(result['task'].subtasks, 1):
        status = "✓" if subtask.success else "✗"
        print(f"  {status} Subtask {i}: {subtask.description[:60]}...")
        if subtask.assigned_agent_role:
            print(f"     Assigned to: {subtask.assigned_agent_role}")

    # Print evolution statistics
    stats = system.get_evolution_statistics()
    print("\nEvolution Statistics:")
    print(f"  Fitness Improvement: {stats['fitness_improvement']:.3f}")
    print(f"  Average Diversity: {stats['avg_diversity']:.3f}")

    print("\nGeneration Progress:")
    for gen in stats['history']:
        print(f"  Gen {gen['generation']}: "
              f"Best={gen['best_fitness']:.3f}, "
              f"Avg={gen['avg_fitness']:.3f}, "
              f"Diversity={gen['diversity']:.3f}")

    print("\n" + "="*70)
    print("Example completed!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
