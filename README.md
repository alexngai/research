# Evolving Multi-Agent Orchestration - Experimental Replication

This is an experimental replication of the approach described in the arXiv paper "Multi-Agent Collaboration via Evolving Orchestration" (2505.19591).

## Overview

This framework implements dynamic multi-agent collaboration using Claude as the underlying LLM. The system evolves agent roles and orchestration strategies based on performance feedback.

## Key Features

- **Dynamic Role Assignment**: Agents adapt their specialized functions based on task characteristics
- **Evolutionary Optimization**: System structure improves through iterative refinement
- **Feedback-Driven Evolution**: Performance metrics guide configuration changes
- **Hierarchical Task Decomposition**: Complex problems broken into manageable subtasks

## Architecture

```
src/
├── agents/          # Agent definitions and role management
├── orchestration/   # Orchestration strategies and evolution
├── tasks/           # Task decomposition and management
├── evaluation/      # Performance metrics and feedback
└── evolution/       # Evolutionary optimization algorithms
```

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set your API key
export ANTHROPIC_API_KEY='your-key-here'

# Verify installation
python test_system.py

# Run a simple example
python examples/simple_example.py
```

See [QUICKSTART.md](QUICKSTART.md) for detailed instructions.

## Usage Example

```python
from src.orchestration.evolving_system import EvolvingMultiAgentSystem
from src.tasks.task_definition import Task

# Define a task
task = Task(
    description="Implement a web scraper with error handling",
    domain="software_development",
    complexity="complex"
)

# Create and run the system
system = EvolvingMultiAgentSystem()

# Let the system evolve the optimal orchestration
result = system.evolve_and_solve(
    task=task,
    generations=5,      # Number of evolutionary generations
    population_size=5,  # Configurations per generation
    verbose=True        # Show progress
)

# Check results
print(f"Success: {result['success']}")
print(f"Quality Score: {result['best_fitness']:.3f}")
print(f"Best Strategy: {result['best_config'].strategy.value}")
```

## What This Does

The system implements the key ideas from the paper:

1. **Task Decomposition**: Breaks complex tasks into subtasks using an LLM agent
2. **Dynamic Orchestration**: Creates multiple orchestration strategies (sequential, parallel, hierarchical, collaborative)
3. **Evolutionary Optimization**: Uses genetic algorithms to evolve configurations over generations
4. **Performance Feedback**: Evaluates each configuration and uses scores to guide evolution
5. **Adaptive Roles**: Assigns specialized agent roles (architect, developer, reviewer, etc.) dynamically

## Examples

- `examples/simple_example.py` - Basic calculator task (quick demo)
- `examples/example_software_task.py` - Complex web scraper task (full demo)

## Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Installation and first steps
- **[PAPER_ANALYSIS.md](PAPER_ANALYSIS.md)** - Detailed analysis of the paper and implementation
- **[requirements.txt](requirements.txt)** - Python dependencies

## Project Structure

```
research/
├── src/
│   ├── agents/               # Agent system
│   │   ├── base_agent.py    # Claude-powered agent base class
│   │   └── agent_roles.py   # 8 specialized agent roles
│   ├── orchestration/        # Orchestration system
│   │   ├── orchestration_config.py    # Configuration management
│   │   ├── orchestration_executor.py  # Executes multi-agent tasks
│   │   └── evolving_system.py         # Main evolutionary system
│   ├── tasks/                # Task management
│   │   ├── task_definition.py   # Task and subtask definitions
│   │   └── task_decomposer.py   # LLM-based task decomposition
│   ├── evaluation/           # Performance evaluation
│   │   └── performance_evaluator.py  # Metrics and feedback
│   └── evolution/            # Evolutionary algorithms
│       └── evolutionary_optimizer.py # Genetic algorithm
├── examples/                 # Example scripts
├── test_system.py           # System verification
└── README.md                # This file
```

## Agent Roles

The system includes 8 specialized agent roles:

- **Architect**: Designs system architecture and high-level solutions
- **Developer**: Implements code and technical solutions
- **Reviewer**: Reviews code and solutions for quality
- **Tester**: Creates tests and validates solutions
- **Planner**: Plans tasks and decomposes problems
- **Researcher**: Researches solutions and gathers information
- **Optimizer**: Optimizes performance and efficiency
- **Coordinator**: Coordinates multi-agent collaboration

## Orchestration Strategies

- **Sequential**: Agents work one after another
- **Parallel**: Independent tasks executed simultaneously
- **Hierarchical**: Tree-like delegation with coordinator
- **Collaborative**: Agents discuss and iterate
- **Hybrid**: Mixed approach

## How It Works

```
1. Task Input → Task Decomposer
                     ↓
2. Subtasks → Initialize Population of Configurations
                     ↓
3. For each generation:
   - Execute each configuration with agents
   - Evaluate performance (quality score)
   - Select best configurations
   - Apply crossover and mutation
   - Create next generation
                     ↓
4. Return best configuration and results
```

## Performance Metrics

Quality scores (0-1 scale) based on:
- Task completion success (40%)
- Subtask success rate (30%)
- Error-free execution (20%)
- Efficiency (10%)

## Paper Reference

**Based on**: "Multi-Agent Collaboration via Evolving Orchestration"
**arXiv**: https://arxiv.org/pdf/2505.19591

This implementation captures the core concepts from the paper:
- ✅ Dynamic orchestration evolution
- ✅ Performance-based feedback
- ✅ Multiple agent roles
- ✅ Task decomposition
- ✅ Evolutionary optimization

## Requirements

- Python 3.8+
- Anthropic API key
- Dependencies: `anthropic`, `pydantic`, `python-dotenv`, `numpy`

## License

Experimental research implementation for educational purposes.