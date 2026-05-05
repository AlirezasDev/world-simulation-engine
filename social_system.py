from world_simulation.world_state import WorldState


class SocialSystem:
    """Simulates human population, social behavior, and conflict."""

    def step(self, state: WorldState, dt_years: float) -> None:
        if state.human_population <= 0.0:
            return

        if state.year < 0:
            growth_rate = 0.0001
        elif state.year < 1800:
            growth_rate = 0.0004
        elif state.year < 1950:
            growth_rate = 0.008
        elif state.year < 1980:
            growth_rate = 0.012
        elif state.year < 2020:
            growth_rate = 0.010
        else:
            growth_rate = 0.006

        tech_factor = 1.0 + 0.05 * state.human_technology
        state.human_population *= 1.0 + growth_rate * dt_years * tech_factor
        state.human_population = min(state.human_population, 12e9)

        conflict_pressure = 0.01 * max(0.0, 1.0 - state.social_trust)
        resource_stress = max(0.0, 1.0 - state.human_resource_index)
        state.human_conflict = min(1.0, state.human_conflict + (conflict_pressure + resource_stress) * 0.001 * dt_years)

        if state.year >= 1800:
            state.social_trust = max(0.0, min(1.0, state.social_trust + 0.00005 * dt_years - 0.00002 * state.human_conflict))
