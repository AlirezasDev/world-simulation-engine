"""Visualization Module Documentation

This module provides comprehensive visualization tools for analyzing world simulation results.

## Functions

### plot_history(history, path=None)
Generates 2D plots with improved scaling and normalization.

**Output:**
- Population (logarithmic scale): Shows exponential growth pattern
- GDP (logarithmic scale): Economic growth visualization
- Temperature (linear scale): Climate evolution with target baseline
- Biodiversity & Conflict: Dual-axis plot for ecosystem and conflict metrics

**Features:**
- Logarithmic scaling for population and GDP (avoids axis compression)
- Time converted to millions of years (Mya) for readability
- Grid overlay for easier metric reading
- Target lines for benchmarking against real-world values
- Dual Y-axes for comparing biodiversity and conflict metrics

**Usage:**
```python
from world_simulation.simulator import WorldSimulator
simulator = WorldSimulator()
final_state = simulator.run(-4500000000, 2026, 100000000)
simulator.report()  # Calls plot_history internally
```

### plot_history_3d(history, path=None)
Generates 3D surface visualization showing relationships between key metrics.

**Visualization:**
- X-axis: Population (normalized)
- Y-axis: GDP (normalized)
- Z-axis: Temperature (normalized)
- Color gradient: Time progression (early = blue/purple, recent = yellow)

**Features:**
- Normalized values for equal scaling on all axes
- Connects data points with lines to show trajectory
- Color gradient indicates time progression through simulation
- Sampling every Nth point for cleaner visualization
- Interactive viewing angle (elev=25, azim=45)

**Usage:**
```python
# Automatically called when generate_3d=True in report()
simulator.report(generate_3d=True)

# Or directly:
from world_simulation.visualization import plot_history_3d
plot_history_3d(simulator.history)
```

### plot_detailed_analysis(history, path=None)
Generates a comprehensive 6-subplot analysis with multiple perspectives.

**Subplot Layout:**
1. Top-left: Population evolution (log scale)
2. Top-middle: GDP evolution (log scale)
3. Top-right: Temperature evolution (linear scale)
4. Bottom-left: Population-GDP relationship (log-log plot)
5. Bottom-middle: Population-Temperature scatter (colored by time)
6. Bottom-right: Summary statistics text box

**Features:**
- Multiple perspectives on the same data
- Relationship analysis between metrics
- Color-coded time progression
- Statistical summary on one subplot
- Detailed numerical ranges and values

**Usage:**
```python
# Automatically called when generate_detailed=True in report()
simulator.report(generate_detailed=True)

# Or directly:
from world_simulation.visualization import plot_detailed_analysis
plot_detailed_analysis(simulator.history)
```

## Key Improvements Over Previous Version

1. **Axis Scaling**: Previous version had severely compressed Y-axes causing visualization artifacts
   - Now uses logarithmic scaling for exponential metrics (population, GDP)
   - Linear scaling where appropriate (temperature, conflict)
   - Proper normalization for 3D plots

2. **Time Axis**: Years converted from absolute values (-4.5 billion to 2026) to millions of years
   - Previous: Hard to read axis labels
   - Now: Clean, readable labels in "Mya" (millions of years ago)

3. **3D Visualization**: Completely new feature
   - Shows relationships between multiple variables simultaneously
   - Normalized axes for equal representation
   - Color gradient indicates temporal progression

4. **Detailed Analysis**: New comprehensive analysis dashboard
   - 6 different perspectives on the same dataset
   - Statistical summary included
   - Relationship plots for cross-variable analysis

## Output Files

When saving to file, the module generates:
- `{path}_2d.png`: Main 2D plots
- `{path}_3d.png`: 3D visualization
- `{path}_detailed.png`: Detailed analysis dashboard

## Example Workflow

```python
from world_simulation.simulator import WorldSimulator

# Run simulation
simulator = WorldSimulator()
final_state = simulator.run(
    start_year=-4500000000,
    end_year=2026,
    step_years=100000000
)

# Evaluate results
errors = simulator.evaluate(final_state)
print(simulator.format_results(final_state, errors))

# Generate all visualizations
simulator.report(
    path="simulation_results.png",
    generate_3d=True,
    generate_detailed=True
)

# Or generate specific visualizations
from world_simulation.visualization import plot_history, plot_history_3d, plot_detailed_analysis

plot_history(simulator.history, "results.png")
plot_history_3d(simulator.history, "results.png")
plot_detailed_analysis(simulator.history, "results.png")
```

## Technical Details

### Logarithmic Scaling
Used for metrics that span multiple orders of magnitude:
- `semilogy()` for population: Ranges from thousands to billions
- `semilogy()` for GDP: Ranges from small values to trillions
- Prevents axis compression and shows growth patterns clearly

### Normalization (for 3D plots)
Each variable normalized to [0, 1] range:
```
normalized = (value - min) / (max - min)
```
Ensures all dimensions have equal visual importance in 3D space.

### Sampling for 3D
To avoid overcrowding in 3D plots, every Nth point is sampled:
```
sample_rate = max(1, len(history) // 50)
```
This maintains trajectory clarity while reducing visual clutter.

## Troubleshooting

### Plot appears empty or shows only data at extremes
- **Cause**: Non-logarithmic scale for exponential data
- **Solution**: The updated visualization uses semilogy() automatically

### 3D plot doesn't display
- **Cause**: Insufficient data points or matplotlib rendering issue
- **Solution**: Check history length, try different viewing angles
- **Workaround**: Use `plt.show()` or save directly with `fig.savefig()`

### Axes are hard to read
- **Cause**: Previous axis labels showing large year values
- **Solution**: Updated code converts to Mya (millions of years)

## Future Enhancements

- Interactive 3D plots with rotation/zoom via plotly
- Animation of time progression
- Real-time plot updates during simulation
- Export to various formats (SVG, PDF)
- Custom color schemes and styling
- Statistical overlays (mean, median, standard deviation)
