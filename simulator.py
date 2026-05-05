from typing import List

try:
    from world_simulation.bio_system import BioSystem
    from world_simulation.economy_system import EconomySystem
    from world_simulation.metrics import aggregate_error, climate_error, gdp_error, population_error
    from world_simulation.physics_engine import PhysicsEngine
    from world_simulation.social_system import SocialSystem
    from world_simulation.visualization import plot_history
    from world_simulation.world_state import WorldState, create_initial_world_state
except ImportError:
    from bio_system import BioSystem
    from economy_system import EconomySystem
    from metrics import aggregate_error, climate_error, gdp_error, population_error
    from physics_engine import PhysicsEngine
    from social_system import SocialSystem
    from visualization import plot_history
    from world_state import WorldState, create_initial_world_state


class WorldSimulator:
    def __init__(self) -> None:
        self.physics = PhysicsEngine()
        self.bio = BioSystem()
        self.social = SocialSystem()
        self.economy = EconomySystem()
        self.history: List[dict] = []

    def step(self, state: WorldState, dt_years: float) -> None:
        self.physics.step(state, dt_years)
        self.bio.step(state, dt_years)
        self.social.step(state, dt_years)
        self.economy.step(state, dt_years)
        self.history.append(state.snapshot())

    def run(self, start_year: int, end_year: int, step_years: int) -> WorldState:
        state = create_initial_world_state()
        state.year = start_year
        state.age_years = abs(start_year)
        for year in range(start_year, end_year, step_years):
            self.step(state, step_years)
        return state

    def evaluate(self, final_state: WorldState) -> dict:
        benchmarks = {
            "population": 8_000_000_000.0,
            "gdp": 100_000.0,
            "temperature": 14.8,
        }
        errors = {
            "population_error": population_error(final_state.human_population, benchmarks["population"]),
            "gdp_error": gdp_error(final_state.human_gdp, benchmarks["gdp"]),
            "climate_error": climate_error(final_state.temperature_c, benchmarks["temperature"]),
        }
        errors["aggregate_error"] = aggregate_error(errors)
        return errors

    def report(self, path: str | None = None) -> None:
        plot_history(self.history, path)


if __name__ == "__main__":
    simulator = WorldSimulator()
    final_state = simulator.run(start_year=-4500000000, end_year=2026, step_years=100000000)
    errors = simulator.evaluate(final_state)
    print("Final state:")
    print(final_state)
    print("Evaluation errors:")
    print(errors)
    simulator.report()
