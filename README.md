# World Simulation Engine

A modular virtual world simulation engine designed to model Earth's physical, biological, social, and economic evolution through time. Simulates planetary dynamics from formation (~4.5 billion years ago) through the modern era.

## Features

- **Modular Architecture**: Independent engines for physics, biology, sociology, and economics
- **Time-based Simulation**: Configurable time steps to balance accuracy and performance
- **Benchmarked Evaluation**: Compare simulation results against real-world historical data
- **CLI Support**: Run simulations with custom parameters from the command line
- **Detailed Metrics**: Track population, GDP, climate, and biodiversity throughout history

## Installation

```bash
# Clone the repository
git clone https://github.com/AlirezasDev/world-simulation-engine.git
cd world-simulation-engine

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Run

```bash
# Run with default parameters (4.5 billion years)
python run_world_simulation.py

# Run with custom parameters
python run_world_simulation.py --start -1000000000 --end 2026 --step 50000000

# Enable verbose logging
python run_world_simulation.py --verbose
```

### Using Examples

```bash
# Run different scenario examples
python examples.py short      # 1 billion years
python examples.py medium     # 2 billion years
python examples.py long       # 4.5 billion years (default)
python examples.py recent     # Last 10,000 years (human history)
```

### As a Python Module

```python
from world_simulation.simulator import WorldSimulator

simulator = WorldSimulator()
final_state = simulator.run(start_year=-4500000000, end_year=2026, step_years=100000000)
errors = simulator.evaluate(final_state)
print(simulator.format_results(final_state, errors))
simulator.report()
```

## Architecture

| Component | Purpose |
|-----------|---------|
| `physics_engine.py` | Planetary and climate dynamics |
| `bio_system.py` | Life emergence, biomass, and biodiversity |
| `social_system.py` | Human population, conflict, and dynamics |
| `economy_system.py` | GDP, resources, and energy intensity |
| `world_state.py` | Central global state and snapshots |
| `metrics.py` | Error metrics for population, GDP, and climate |
| `visualization.py` | Plotting of simulation history |
| `simulator.py` | Orchestration and evaluation |

## Project Goals

- Start from early planetary conditions and evolve toward the modern era
- Use modular engines to model different domains independently
- Support comparison with real-world benchmark data
- Run efficiently on consumer hardware (laptop)
- Provide extensible framework for climate and historical modeling

## Future Enhancements

- Adaptive phase-based stepping for geological and historical eras
- Detailed population dynamics and demographic models
- Advanced climate and carbon cycle modeling
- Integration with real climate datasets (IPCC, NOAA)
- Calibration via parameter optimization or machine learning
- Interactive visualization dashboard
- Export results to JSON/CSV for analysis

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
