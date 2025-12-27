"""Evolutionary optimization for orchestration configurations."""

import random
from typing import List, Dict, Any, Tuple
from ..orchestration.orchestration_config import (
    OrchestrationConfig,
    OrchestrationStrategy,
    AgentAssignment
)
from ..agents.agent_roles import get_all_roles


class EvolutionaryOptimizer:
    """Optimizes orchestration configurations using evolutionary algorithms."""

    def __init__(
        self,
        population_size: int = 5,
        mutation_rate: float = 0.3,
        crossover_rate: float = 0.5
    ):
        """
        Initialize the evolutionary optimizer.

        Args:
            population_size: Number of configurations in population
            mutation_rate: Probability of mutation
            crossover_rate: Probability of crossover
        """
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.available_roles = list(get_all_roles().keys())

    def initialize_population(
        self,
        num_subtasks: int,
        subtask_ids: List[str]
    ) -> List[OrchestrationConfig]:
        """
        Create initial population of configurations.

        Args:
            num_subtasks: Number of subtasks to assign
            subtask_ids: List of subtask IDs

        Returns:
            List of initial configurations
        """
        population = []

        for _ in range(self.population_size):
            # Random strategy
            strategy = random.choice(list(OrchestrationStrategy))

            config = OrchestrationConfig(
                strategy=strategy,
                communication_pattern=random.choice(["direct", "broadcast", "hierarchical"]),
                max_iterations=random.randint(2, 5),
                collaboration_enabled=random.choice([True, False])
            )

            # Assign random roles to subtasks
            for subtask_id in subtask_ids:
                role = random.choice(self.available_roles)
                config.add_assignment(role, subtask_id, priority=random.randint(1, 3))

            population.append(config)

        return population

    def evolve_generation(
        self,
        population: List[OrchestrationConfig],
        fitness_scores: List[float],
        subtask_ids: List[str]
    ) -> List[OrchestrationConfig]:
        """
        Evolve to next generation.

        Args:
            population: Current population
            fitness_scores: Fitness score for each configuration
            subtask_ids: List of subtask IDs

        Returns:
            Next generation of configurations
        """
        # Selection: Keep top performers
        sorted_pop = [
            config for _, config in
            sorted(zip(fitness_scores, population), key=lambda x: x[0], reverse=True)
        ]

        # Elitism: Keep best 2
        next_generation = sorted_pop[:2]

        # Generate offspring
        while len(next_generation) < self.population_size:
            # Selection
            parent1, parent2 = self._select_parents(sorted_pop, fitness_scores)

            # Crossover
            if random.random() < self.crossover_rate:
                offspring = self._crossover(parent1, parent2, subtask_ids)
            else:
                offspring = parent1.clone()

            # Mutation
            if random.random() < self.mutation_rate:
                offspring = self._mutate(offspring, subtask_ids)

            next_generation.append(offspring)

        return next_generation[:self.population_size]

    def _select_parents(
        self,
        population: List[OrchestrationConfig],
        fitness_scores: List[float]
    ) -> Tuple[OrchestrationConfig, OrchestrationConfig]:
        """Select two parents using tournament selection."""
        def tournament_select():
            # Select 3 random individuals
            indices = random.sample(range(len(population)), min(3, len(population)))
            # Return the one with highest fitness
            best_idx = max(indices, key=lambda i: fitness_scores[i])
            return population[best_idx]

        return tournament_select(), tournament_select()

    def _crossover(
        self,
        parent1: OrchestrationConfig,
        parent2: OrchestrationConfig,
        subtask_ids: List[str]
    ) -> OrchestrationConfig:
        """
        Perform crossover between two configurations.

        Args:
            parent1: First parent
            parent2: Second parent
            subtask_ids: List of subtask IDs

        Returns:
            Offspring configuration
        """
        # Create offspring with mixed traits
        offspring = OrchestrationConfig(
            strategy=random.choice([parent1.strategy, parent2.strategy]),
            communication_pattern=random.choice([
                parent1.communication_pattern,
                parent2.communication_pattern
            ]),
            max_iterations=random.choice([
                parent1.max_iterations,
                parent2.max_iterations
            ]),
            collaboration_enabled=random.choice([
                parent1.collaboration_enabled,
                parent2.collaboration_enabled
            ])
        )

        # Mix agent assignments
        for subtask_id in subtask_ids:
            # Randomly choose assignment from either parent
            parent = random.choice([parent1, parent2])
            role = parent.get_assignment_for_subtask(subtask_id)

            if role:
                offspring.add_assignment(role, subtask_id)
            else:
                # Fallback to random role
                offspring.add_assignment(
                    random.choice(self.available_roles),
                    subtask_id
                )

        return offspring

    def _mutate(
        self,
        config: OrchestrationConfig,
        subtask_ids: List[str]
    ) -> OrchestrationConfig:
        """
        Mutate a configuration.

        Args:
            config: Configuration to mutate
            subtask_ids: List of subtask IDs

        Returns:
            Mutated configuration
        """
        mutated = config.clone()

        # Randomly mutate one aspect
        mutation_type = random.choice([
            "strategy",
            "communication",
            "iterations",
            "collaboration",
            "assignment"
        ])

        if mutation_type == "strategy":
            mutated.strategy = random.choice(list(OrchestrationStrategy))

        elif mutation_type == "communication":
            mutated.communication_pattern = random.choice([
                "direct", "broadcast", "hierarchical"
            ])

        elif mutation_type == "iterations":
            mutated.max_iterations = random.randint(2, 5)

        elif mutation_type == "collaboration":
            mutated.collaboration_enabled = not mutated.collaboration_enabled

        elif mutation_type == "assignment":
            # Randomly change one assignment
            if mutated.agent_assignments and subtask_ids:
                idx = random.randint(0, len(mutated.agent_assignments) - 1)
                mutated.agent_assignments[idx].role_name = random.choice(
                    self.available_roles
                )

        return mutated

    def adaptive_mutation_rate(self, generation: int, max_generations: int) -> float:
        """
        Calculate adaptive mutation rate that decreases over generations.

        Args:
            generation: Current generation number
            max_generations: Maximum number of generations

        Returns:
            Adjusted mutation rate
        """
        # Start high, decrease linearly
        min_rate = 0.1
        max_rate = 0.5
        progress = generation / max_generations
        return max_rate - (max_rate - min_rate) * progress

    def get_diversity_score(self, population: List[OrchestrationConfig]) -> float:
        """
        Calculate diversity of the population.

        Args:
            population: Current population

        Returns:
            Diversity score (0-1)
        """
        if len(population) < 2:
            return 0.0

        # Count unique strategies
        strategies = set(config.strategy for config in population)
        strategy_diversity = len(strategies) / len(OrchestrationStrategy)

        # Count unique communication patterns
        patterns = set(config.communication_pattern for config in population)
        pattern_diversity = len(patterns) / 3  # 3 possible patterns

        return (strategy_diversity + pattern_diversity) / 2
