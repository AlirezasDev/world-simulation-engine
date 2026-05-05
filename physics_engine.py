from world_simulation.world_state import WorldState


class PhysicsEngine:
    """Handles long-term planetary and climate dynamics."""

    def step(self, state: WorldState, dt_years: float) -> None:
        state.age_years += dt_years
        state.year += int(dt_years)

        state.ocean_coverage = min(0.8, state.ocean_coverage + 0.00001 * dt_years)
        state.continental_area = min(0.5, state.continental_area + 0.000005 * dt_years)

        co2_change = -0.0002 * dt_years + 0.02 * state.biomass_index
        state.co2_ppm = max(180.0, state.co2_ppm + co2_change)

        climate_sensitivity = 0.015
        state.temperature_c = 14.0 + climate_sensitivity * (state.co2_ppm - 280.0) + 0.002 * (state.ocean_coverage - 0.7)

        if state.year >= -3000000000:
            state.temperature_c = max(0.0, min(40.0, state.temperature_c))

        state.temperature_c = round(state.temperature_c, 3)
