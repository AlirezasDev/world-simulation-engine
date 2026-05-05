# World Simulation Project

A modular virtual world simulation engine designed to model Earth's
physical, biological, social, and economic evolution through time.

## Architecture

- `physics_engine.py`: Planetary and climate dynamics
- `bio_system.py`: Life emergence, biomass, and biodiversity
- `social_system.py`: Human population, conflict, and social dynamics
- `economy_system.py`: GDP, resources, and energy intensity
- `world_state.py`: Central global state and snapshots
- `metrics.py`: Error metrics for population, GDP, and climate
- `visualization.py`: Basic plotting of simulation history
- `simulator.py`: Orchestration, time stepping, and evaluation

## How to run

```bash
cd d:\Hackathons\mofid-data-analysis-hackathon\world_simulation
python simulator.py
```

## Design goals

- Start from an early planetary state and evolve toward the modern era
- Use time steps and modular engines to model different domains
- Support comparison with benchmark real-world values
- Keep the implementation lightweight enough to run on a laptop

## Next steps

- Add adaptive phase-based stepping for geological and historical eras
- Implement detailed population, economy, and climate models
- Add reinforcement learning or evolutionary calibration for parameter tuning
- Connect to GIS and climate datasets for higher fidelity
