import matplotlib.pyplot as plt
from world_simulation.world_state import WorldState


def plot_history(history: list[dict], path: str | None = None) -> None:
    years = [record["year"] for record in history]
    population = [record["human_population"] for record in history]
    gdp = [record["human_gdp"] for record in history]
    temperature = [record["temperature_c"] for record in history]
    conflict = [record["human_conflict"] for record in history]

    fig, axes = plt.subplots(3, 1, figsize=(10, 12), tight_layout=True)
    axes[0].plot(years, population, label="Population (people)")
    axes[0].set_ylabel("Population")
    axes[0].legend()

    axes[1].plot(years, gdp, label="GDP (relative units)", color="green")
    axes[1].set_ylabel("GDP")
    axes[1].legend()

    axes[2].plot(years, temperature, label="Temperature (°C)", color="red")
    axes[2].set_ylabel("Temperature")
    axes[2].legend()

    if path:
        fig.savefig(path)
    else:
        plt.show()
