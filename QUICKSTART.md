# Quick Start Guide

## Installation

1. **Clone or navigate to the repository**
```bash
cd /path/to/research
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up your Anthropic API key**
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

## Verify Installation

```bash
python test_system.py
```

You should see all tests pass with ✓ marks.

## Run Your First Example

### Simple Example (Recommended for first run)
```bash
python examples/simple_example.py
```

This will:
- Create a simple calculator implementation task
- Evolve orchestration over 2 generations
- Compare evolved vs. fixed configuration
- Show quality improvements

**Expected runtime**: 2-5 minutes

### Software Development Example
```bash
python examples/example_software_task.py
```

This will:
- Create a complex web scraper task
- Decompose it into subtasks
- Evolve orchestration over 3 generations
- Show detailed evolution progress

**Expected runtime**: 5-10 minutes

## Understanding the Output

### Generation Progress
```
Generation 1/3
─────────────────────────────────────
  Testing configuration 1/4...
    Strategy: sequential
    Quality Score: 0.650
    Success: True
```

This shows each configuration being tested and its quality score (0-1 scale).

### Final Results
```
Best Configuration:
  Strategy: collaborative
  Quality Score: 0.850
  Success: True
```

Higher quality scores indicate better performance.

### Evolution Statistics
```
Generation Progress:
  Gen 1: Best=0.650, Avg=0.500, Diversity=0.750
  Gen 2: Best=0.750, Avg=0.650, Diversity=0.625
  Gen 3: Best=0.850, Avg=0.775, Diversity=0.500
```

Watch for:
- **Best score increasing**: Evolution is working
- **Average improving**: Population getting better
- **Diversity decreasing**: Convergence happening

## Create Your Own Task

```python
from src.orchestration.evolving_system import EvolvingMultiAgentSystem
from src.tasks.task_definition import Task

# Define your task
task = Task(
    description="Your task description here",
    domain="software_development",  # or "problem_solving", "data_analysis"
    complexity="moderate",  # "simple", "moderate", or "complex"
    context={
        "additional": "context",
        "requirements": ["req1", "req2"]
    }
)

# Create and run the system
system = EvolvingMultiAgentSystem()
result = system.evolve_and_solve(
    task=task,
    generations=5,      # More generations = better optimization
    population_size=5,  # Larger population = more diversity
    verbose=True        # Show detailed progress
)

# Check results
print(f"Success: {result['success']}")
print(f"Quality: {result['best_fitness']}")
```

## Customization Options

### Adjust Evolution Parameters

```python
# Quick test (2-3 minutes)
result = system.evolve_and_solve(
    task=task,
    generations=2,
    population_size=3
)

# Thorough optimization (10-15 minutes)
result = system.evolve_and_solve(
    task=task,
    generations=10,
    population_size=8
)
```

### Use Specific Configuration

```python
from src.orchestration.orchestration_config import (
    OrchestrationConfig,
    OrchestrationStrategy
)

# Create a specific configuration
config = OrchestrationConfig(
    strategy=OrchestrationStrategy.COLLABORATIVE,
    communication_pattern="broadcast",
    max_iterations=5,
    collaboration_enabled=True
)

# Use it without evolution
result = system.solve_with_config(task, config, verbose=True)
```

### Available Strategies

- `SEQUENTIAL`: Agents work one after another (fastest)
- `PARALLEL`: Independent tasks executed together (efficient)
- `HIERARCHICAL`: Coordinator manages workflow (organized)
- `COLLABORATIVE`: Agents discuss and iterate (highest quality)
- `HYBRID`: Mixed approach (balanced)

### Available Agent Roles

- **architect**: Designs system architecture
- **developer**: Implements code
- **reviewer**: Reviews quality
- **tester**: Creates tests
- **planner**: Plans and decomposes tasks
- **researcher**: Researches solutions
- **optimizer**: Optimizes performance
- **coordinator**: Coordinates workflow

## Interpreting Results

### Quality Score Breakdown

The quality score (0-1) is composed of:
- 40%: Task completion success
- 30%: Subtask success rate
- 20%: Error-free execution
- 10%: Efficiency (fewer iterations)

### When to Use Evolution vs. Fixed Config

**Use Evolution when**:
- Task is complex and novel
- Unsure which strategy works best
- Want optimal performance
- Have time for multiple generations

**Use Fixed Config when**:
- Task is simple and well-understood
- Know which strategy works
- Need fast execution
- Prototyping or testing

## Troubleshooting

### "ANTHROPIC_API_KEY must be set"
```bash
export ANTHROPIC_API_KEY='sk-ant-...'
```

### Import errors
```bash
# Make sure you're in the research directory
cd /path/to/research
python test_system.py
```

### Slow execution
- Reduce `generations` (try 2-3)
- Reduce `population_size` (try 3-4)
- Use simpler tasks for testing

### Low quality scores
- Increase `max_iterations` in config
- Try `COLLABORATIVE` strategy
- Enable `collaboration_enabled=True`
- Provide more context in task definition

## Next Steps

1. ✅ Run `test_system.py` to verify installation
2. ✅ Try `simple_example.py` to see basic functionality
3. ✅ Run `example_software_task.py` for full demo
4. ✅ Create your own task
5. ✅ Experiment with different strategies and parameters
6. ✅ Read `PAPER_ANALYSIS.md` for deeper understanding

## Performance Tips

### For faster results:
- Use fewer generations (2-3)
- Smaller population size (3-4)
- Sequential or parallel strategies
- Disable collaboration for simple tasks

### For better quality:
- More generations (5-10)
- Larger population (5-8)
- Collaborative or hierarchical strategies
- Enable collaboration
- Higher max_iterations (4-5)

### For balanced approach:
- 3-5 generations
- Population of 5
- Hybrid strategy
- Collaboration enabled
- 3 max_iterations

## Support

For issues or questions:
1. Check `PAPER_ANALYSIS.md` for implementation details
2. Review example code in `examples/`
3. Ensure API key is set correctly
4. Verify all imports work with `test_system.py`

Happy experimenting! 🚀
