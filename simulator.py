from typing import List

try:
    from world_simulation.bio_system import BioSystem
    from world_simulation.economy_system import EconomySystem
    from world_simulation.metrics import aggregate_error, climate_error, gdp_error, population_error
    from world_simulation.physics_engine import PhysicsEngine
    from world_simulation.social_system import SocialSystem
    from world_simulation.visualization import plot_history, plot_history_3d, plot_detailed_analysis
    from world_simulation.world_state import WorldState, create_initial_world_state
except ImportError:
    from bio_system import BioSystem
    from economy_system import EconomySystem
    from metrics import aggregate_error, climate_error, gdp_error, population_error
    from physics_engine import PhysicsEngine
    from social_system import SocialSystem
    from visualization import plot_history, plot_history_3d, plot_detailed_analysis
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
        """Evaluate final state against historical benchmarks with detailed metrics."""
        benchmarks = {
            "population": 8_000_000_000.0,
            "gdp": 100_000.0,
            "temperature": 14.8,
        }
        errors = {
            "population": {
                "actual": final_state.human_population,
                "expected": benchmarks["population"],
                "error": population_error(final_state.human_population, benchmarks["population"]),
            },
            "gdp": {
                "actual": final_state.human_gdp,
                "expected": benchmarks["gdp"],
                "error": gdp_error(final_state.human_gdp, benchmarks["gdp"]),
            },
            "climate": {
                "actual": final_state.temperature_c,
                "expected": benchmarks["temperature"],
                "error": climate_error(final_state.temperature_c, benchmarks["temperature"]),
            },
        }
        errors["aggregate_error"] = aggregate_error({
            "population": errors["population"]["error"],
            "gdp": errors["gdp"]["error"],
            "climate": errors["climate"]["error"],
        })
        return errors

    def format_results(self, final_state: WorldState, errors: dict) -> str:
        """Format simulation results as a readable string."""
        lines = []
        lines.append("\n" + "="*70)
        lines.append("SIMULATION METRICS & EVALUATION")
        lines.append("="*70)
        
        lines.append("\nFinal World State:")
        lines.append(f"  Year: {final_state.year:,}")
        lines.append(f"  Age: {final_state.age_years:,} years")
        lines.append(f"  Human Population: {final_state.human_population:,.0f}")
        lines.append(f"  Total GDP: ${final_state.human_gdp:,.0f} billion")
        lines.append(f"  Temperature: {final_state.temperature_c:.2f}°C")
        lines.append(f"  Biodiversity Index: {final_state.biodiversity_index:.2f}")
        
        lines.append("\nError Analysis:")
        lines.append("-"*70)
        for metric, data in errors.items():
            if metric == "aggregate_error":
                lines.append(f"\nAggregate Error (Combined): {data:.4f}")
            else:
                lines.append(f"\n{metric.replace('_', ' ').title()}:")
                lines.append(f"  Actual: {data['actual']:.2f}")
                lines.append(f"  Expected: {data['expected']:.2f}")
                lines.append(f"  Error: {data['error']:.4f}")
        
        lines.append("\n" + "="*70)
        return "\n".join(lines)

    def report(self, path: str | None = None, generate_3d: bool = True, generate_detailed: bool = True) -> None:
        """Generate comprehensive visualization reports of simulation history.
        
        Args:
            path: Optional file path to save figures
            generate_3d: Whether to generate 3D visualization (default: True)
            generate_detailed: Whether to generate detailed analysis plots (default: True)
        """
        print("Generating 2D visualization...")
        plot_history(self.history, path)
        
        if generate_3d:
            print("Generating 3D visualization...")
            plot_history_3d(self.history, path)
        
        if generate_detailed:
            print("Generating detailed analysis plots...")
            plot_detailed_analysis(self.history, path)
        
        print("Visualization reports completed!")


if __name__ == "__main__":
    simulator = WorldSimulator()
    final_state = simulator.run(start_year=-4500000000, end_year=2026, step_years=100000000)
    errors = simulator.evaluate(final_state)
    print(simulator.format_results(final_state, errors))
    simulator.report()
