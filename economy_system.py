from world_simulation.world_state import WorldState


class EconomySystem:
    """Simulates resource exploitation, GDP, and technology-driven economy."""

    def step(self, state: WorldState, dt_years: float) -> None:
        if state.human_population <= 0.0:
            return

        baseline_gdp = 6000.0
        population_factor = state.human_population / 1e9
        tech_factor = 1.0 + 0.5 * state.human_technology
        resource_factor = max(0.1, state.human_resource_index)

        state.human_gdp = baseline_gdp * population_factor * tech_factor * resource_factor

        state.human_resource_index = max(0.1, state.human_resource_index - 0.000005 * state.human_population * dt_years)
        state.energy_intensity = min(1.0, 0.2 + 0.05 * state.human_technology)

        if state.year >= 1800:
            state.human_gdp *= 1.0 + 0.02 * dt_years

        state.human_resource_index = min(1.0, state.human_resource_index)
