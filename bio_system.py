from world_simulation.world_state import WorldState


class BioSystem:
    """Simulates biological emergence, biomass, and biodiversity."""

    def step(self, state: WorldState, dt_years: float) -> None:
        if state.year < -3800000000:
            growth = 0.0
        elif state.year < -1000000000:
            growth = 1e-12 * dt_years
        elif state.year < -541000000:
            growth = 2e-11 * dt_years
        elif state.year < -100000000:
            growth = 5e-10 * dt_years
        elif state.year < -10000000:
            growth = 3e-9 * dt_years
        else:
            growth = 1e-8 * dt_years

        state.biomass_index = min(1.0, max(0.0, state.biomass_index + growth))

        biodiversity_gain = 0.000001 * state.biomass_index * dt_years
        if state.year > -540000000:
            biodiversity_gain *= 1.5
        state.biodiversity_index = min(1.0, state.biodiversity_index + biodiversity_gain)

        if state.year >= -5000000 and state.human_population <= 0.0:
            state.human_population = 1000.0
            state.human_technology = 0.01

        if state.human_population > 0.0:
            tech_growth = 1e-6 * state.human_population * dt_years
            state.human_technology = min(10.0, state.human_technology + tech_growth)

        state.human_population = max(0.0, state.human_population)
