"""Test script to verify the system components."""

import os
import sys

# Test imports
print("Testing imports...")

try:
    from src.tasks.task_definition import Task, SubTask, TaskDomain, TaskComplexity
    print("✓ Task definitions")
except Exception as e:
    print(f"✗ Task definitions: {e}")
    sys.exit(1)

try:
    from src.agents.base_agent import Agent, AgentRole
    print("✓ Base agent")
except Exception as e:
    print(f"✗ Base agent: {e}")
    sys.exit(1)

try:
    from src.agents.agent_roles import AVAILABLE_ROLES, get_role
    print("✓ Agent roles")
except Exception as e:
    print(f"✗ Agent roles: {e}")
    sys.exit(1)

try:
    from src.orchestration.orchestration_config import OrchestrationConfig, OrchestrationStrategy
    print("✓ Orchestration config")
except Exception as e:
    print(f"✗ Orchestration config: {e}")
    sys.exit(1)

try:
    from src.tasks.task_decomposer import TaskDecomposer
    print("✓ Task decomposer")
except Exception as e:
    print(f"✗ Task decomposer: {e}")
    sys.exit(1)

try:
    from src.evaluation.performance_evaluator import PerformanceEvaluator
    print("✓ Performance evaluator")
except Exception as e:
    print(f"✗ Performance evaluator: {e}")
    sys.exit(1)

try:
    from src.evolution.evolutionary_optimizer import EvolutionaryOptimizer
    print("✓ Evolutionary optimizer")
except Exception as e:
    print(f"✗ Evolutionary optimizer: {e}")
    sys.exit(1)

try:
    from src.orchestration.orchestration_executor import OrchestrationExecutor
    print("✓ Orchestration executor")
except Exception as e:
    print(f"✗ Orchestration executor: {e}")
    sys.exit(1)

try:
    from src.orchestration.evolving_system import EvolvingMultiAgentSystem
    print("✓ Evolving system")
except Exception as e:
    print(f"✗ Evolving system: {e}")
    sys.exit(1)

print("\n" + "="*60)
print("All imports successful!")
print("="*60)

# Test basic functionality
print("\nTesting basic functionality...\n")

# Test task creation
print("1. Creating a task...")
task = Task(
    description="Test task",
    domain=TaskDomain.SOFTWARE_DEVELOPMENT.value,
    complexity=TaskComplexity.SIMPLE.value
)
print(f"   ✓ Task created: {task.description}")

# Test subtask
print("\n2. Creating subtasks...")
subtask = SubTask(
    id="test_1",
    description="Test subtask",
    assigned_agent_role="developer"
)
task.add_subtask(subtask)
print(f"   ✓ Subtask added: {subtask.id}")

# Test role retrieval
print("\n3. Testing agent roles...")
for role_name in list(AVAILABLE_ROLES.keys())[:3]:
    role = get_role(role_name)
    print(f"   ✓ {role_name}: {role.description}")

# Test configuration
print("\n4. Creating orchestration config...")
config = OrchestrationConfig(
    strategy=OrchestrationStrategy.SEQUENTIAL,
    communication_pattern="direct"
)
config.add_assignment("developer", "test_1")
print(f"   ✓ Config created with {config.strategy.value} strategy")

# Test optimizer
print("\n5. Testing evolutionary optimizer...")
optimizer = EvolutionaryOptimizer(population_size=3)
population = optimizer.initialize_population(1, ["test_1"])
print(f"   ✓ Initialized population of {len(population)} configurations")

# Test evaluator
print("\n6. Testing performance evaluator...")
evaluator = PerformanceEvaluator()
print(f"   ✓ Evaluator created")

# Test serialization
print("\n7. Testing serialization...")
task_dict = task.to_dict()
config_dict = config.to_dict()
print(f"   ✓ Task serialized: {len(task_dict)} fields")
print(f"   ✓ Config serialized: {len(config_dict)} fields")

print("\n" + "="*60)
print("All tests passed!")
print("="*60)

# Check API key
print("\nChecking environment...")
if os.getenv("ANTHROPIC_API_KEY"):
    print("✓ ANTHROPIC_API_KEY is set")
    print("\nSystem is ready to run! Try:")
    print("  python examples/simple_example.py")
    print("  python examples/example_software_task.py")
else:
    print("✗ ANTHROPIC_API_KEY not set")
    print("\nTo use the system, set your API key:")
    print("  export ANTHROPIC_API_KEY='your-key-here'")

print()
