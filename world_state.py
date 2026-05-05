from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class WorldState:
    year: int
    age_years: float
    co2_ppm: float
    temperature_c: float
    ocean_coverage: float
    continental_area: float
    biomass_index: float
    biodiversity_index: float
    human_population: float
    human_technology: float
    human_gdp: float
    human_conflict: float
    human_resource_index: float
    social_trust: float
    energy_intensity: float
    historical_log: List[Dict] = field(default_factory=list)

    def snapshot(self) -> Dict:
        return {
            "year": self.year,
            "age_years": self.age_years,
            "co2_ppm": self.co2_ppm,
            "temperature_c": self.temperature_c,
            "biomass_index": self.biomass_index,
            "biodiversity_index": self.biodiversity_index,
            "human_population": self.human_population,
            "human_technology": self.human_technology,
            "human_gdp": self.human_gdp,
            "human_conflict": self.human_conflict,
            "human_resource_index": self.human_resource_index,
            "social_trust": self.social_trust,
            "energy_intensity": self.energy_intensity,
        }


def create_initial_world_state() -> WorldState:
    return WorldState(
        year=-4500000000,
        age_years=0.0,
        co2_ppm=40000.0,
        temperature_c=70.0,
        ocean_coverage=0.1,
        continental_area=0.05,
        biomass_index=0.01,
        biodiversity_index=0.0,
        human_population=0.0,
        human_technology=0.0,
        human_gdp=0.0,
        human_conflict=0.0,
        human_resource_index=1.0,
        social_trust=0.1,
        energy_intensity=0.0,
    )
