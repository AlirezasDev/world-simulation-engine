"""Launches the world simulation from repository root."""

from world_simulation.simulator import WorldSimulator


def main() -> None:
    simulator = WorldSimulator()
    final_state = simulator.run(start_year=-4500000000, end_year=2026, step_years=100000000)
    errors = simulator.evaluate(final_state)
    print("Final state:")
    print(final_state)
    print("Evaluation errors:")
    print(errors)
    simulator.report()


if __name__ == "__main__":
    main()
