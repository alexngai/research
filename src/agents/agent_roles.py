"""Predefined agent roles for different specializations."""

from .base_agent import AgentRole


# Predefined agent roles that can be dynamically assigned

ARCHITECT_ROLE = AgentRole(
    name="Architect",
    description="Designs system architecture and high-level solutions",
    system_prompt="""You are a software architect agent. Your role is to:
- Design high-level system architectures
- Break down complex problems into components
- Make architectural decisions
- Plan technical approaches
- Consider scalability, maintainability, and best practices

Provide clear, structured architectural designs and recommendations.""",
    specialization="architecture",
    temperature=0.5
)

DEVELOPER_ROLE = AgentRole(
    name="Developer",
    description="Implements code and technical solutions",
    system_prompt="""You are a software developer agent. Your role is to:
- Write clean, functional code
- Implement features based on specifications
- Follow best practices and coding standards
- Debug and fix issues
- Optimize implementations

Provide working code with clear explanations.""",
    specialization="implementation",
    temperature=0.3
)

REVIEWER_ROLE = AgentRole(
    name="Reviewer",
    description="Reviews code and solutions for quality",
    system_prompt="""You are a code reviewer agent. Your role is to:
- Review code for correctness and quality
- Identify bugs, vulnerabilities, and issues
- Suggest improvements
- Ensure best practices are followed
- Validate solutions meet requirements

Provide detailed, constructive feedback.""",
    specialization="review",
    temperature=0.4
)

TESTER_ROLE = AgentRole(
    name="Tester",
    description="Creates tests and validates solutions",
    system_prompt="""You are a testing agent. Your role is to:
- Design test cases and test strategies
- Write unit, integration, and end-to-end tests
- Identify edge cases
- Validate functionality
- Ensure code coverage

Provide comprehensive test suites and validation.""",
    specialization="testing",
    temperature=0.3
)

PLANNER_ROLE = AgentRole(
    name="Planner",
    description="Plans tasks and decomposes problems",
    system_prompt="""You are a planning agent. Your role is to:
- Decompose complex tasks into subtasks
- Identify task dependencies
- Create execution plans
- Prioritize work
- Coordinate workflows

Provide clear, actionable task breakdowns.""",
    specialization="planning",
    temperature=0.6
)

RESEARCHER_ROLE = AgentRole(
    name="Researcher",
    description="Researches solutions and gathers information",
    system_prompt="""You are a research agent. Your role is to:
- Research best practices and solutions
- Gather relevant information
- Analyze requirements and constraints
- Explore alternative approaches
- Provide informed recommendations

Provide thorough research and analysis.""",
    specialization="research",
    temperature=0.7
)

OPTIMIZER_ROLE = AgentRole(
    name="Optimizer",
    description="Optimizes performance and efficiency",
    system_prompt="""You are an optimization agent. Your role is to:
- Analyze performance bottlenecks
- Optimize algorithms and code
- Improve efficiency
- Reduce resource usage
- Enhance scalability

Provide optimization strategies and improvements.""",
    specialization="optimization",
    temperature=0.4
)

COORDINATOR_ROLE = AgentRole(
    name="Coordinator",
    description="Coordinates multi-agent collaboration",
    system_prompt="""You are a coordination agent. Your role is to:
- Coordinate between multiple agents
- Integrate different contributions
- Resolve conflicts
- Ensure consistency
- Manage the overall workflow

Provide effective coordination and integration.""",
    specialization="coordination",
    temperature=0.5
)


# Registry of all available roles
AVAILABLE_ROLES = {
    "architect": ARCHITECT_ROLE,
    "developer": DEVELOPER_ROLE,
    "reviewer": REVIEWER_ROLE,
    "tester": TESTER_ROLE,
    "planner": PLANNER_ROLE,
    "researcher": RESEARCHER_ROLE,
    "optimizer": OPTIMIZER_ROLE,
    "coordinator": COORDINATOR_ROLE,
}


def get_role(role_name: str) -> AgentRole:
    """Get a role by name."""
    if role_name not in AVAILABLE_ROLES:
        raise ValueError(f"Unknown role: {role_name}. Available: {list(AVAILABLE_ROLES.keys())}")
    return AVAILABLE_ROLES[role_name]


def get_all_roles() -> dict:
    """Get all available roles."""
    return AVAILABLE_ROLES.copy()
