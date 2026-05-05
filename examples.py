"""Example scenarios for the world simulation engine."""

from world_simulation.simulator import WorldSimulator


def scenario_short_run() -> None:
    """Quick scenario: simulate 1 billion years in 10 million year steps."""
    print("Running short scenario (1 billion years)...")
    simulator = WorldSimulator()
    final_state = simulator.run(
        start_year=-1_000_000_000,
        end_year=2026,
        step_years=10_000_000
    )
    errors = simulator.evaluate(final_state)
    print(simulator.format_results(final_state, errors))


def scenario_medium_run() -> None:
    """Medium scenario: simulate 2 billion years in 50 million year steps."""
    print("Running medium scenario (2 billion years)...")
    simulator = WorldSimulator()
    final_state = simulator.run(
        start_year=-2_000_000_000,
        end_year=2026,
        step_years=50_000_000
    )
    errors = simulator.evaluate(final_state)
    print(simulator.format_results(final_state, errors))


def scenario_long_run() -> None:
    """Long scenario: full run from Earth formation to 2026."""
    print("Running long scenario (4.5 billion years)...")
    simulator = WorldSimulator()
    final_state = simulator.run(
        start_year=-4_500_000_000,
        end_year=2026,
        step_years=100_000_000
    )
    errors = simulator.evaluate(final_state)
    print(simulator.format_results(final_state, errors))


def scenario_recent_only() -> None:
    """Recent scenario: simulate only last 10,000 years (human history)."""
    print("Running recent scenario (10,000 years)...")
    simulator = WorldSimulator()
    final_state = simulator.run(
        start_year=-10_000,
        end_year=2026,
        step_years=1_000
    )
    errors = simulator.evaluate(final_state)
    print(simulator.format_results(final_state, errors))


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        scenario = sys.argv[1].lower()
        if scenario == "short":
            scenario_short_run()
        elif scenario == "medium":
            scenario_medium_run()
        elif scenario == "long":
            scenario_long_run()
        elif scenario == "recent":
            scenario_recent_only()
        else:
            print(f"Unknown scenario: {scenario}")
            print("Available: short, medium, long, recent")
    else:
        print("Usage: python examples.py [scenario]")
        print("Available scenarios: short, medium, long, recent")
