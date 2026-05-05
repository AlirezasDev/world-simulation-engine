import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from world_simulation.world_state import WorldState


def plot_history(history: list[dict], path: str | None = None) -> None:
    """Generate 2D and 3D visualizations of simulation history.
    
    Args:
        history: List of world state snapshots
        path: Optional file path to save figures
    """
    if not history:
        print("No history to plot")
        return
    
    years = np.array([record["year"] for record in history])
    population = np.array([record["human_population"] for record in history])
    gdp = np.array([record["human_gdp"] for record in history])
    temperature = np.array([record["temperature_c"] for record in history])
    conflict = np.array([record["human_conflict"] for record in history])
    biodiversity = np.array([record.get("biodiversity_index", 0.5) for record in history])
    
    # Convert years to millions of years for better readability
    years_millions = years / 1_000_000
    
    # Create 2D plots with improved scaling
    fig, axes = plt.subplots(2, 2, figsize=(15, 10), tight_layout=True)
    
    # Population (logarithmic scale)
    axes[0, 0].semilogy(years_millions, population, label="Population", color="blue", linewidth=2)
    axes[0, 0].set_xlabel("Time (millions of years)")
    axes[0, 0].set_ylabel("Population (log scale)")
    axes[0, 0].set_title("Population Growth (Logarithmic Scale)")
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].legend()
    
    # GDP (logarithmic scale)
    axes[0, 1].semilogy(years_millions, gdp + 1, label="GDP", color="green", linewidth=2)
    axes[0, 1].set_xlabel("Time (millions of years)")
    axes[0, 1].set_ylabel("GDP (log scale)")
    axes[0, 1].set_title("GDP Growth (Logarithmic Scale)")
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].legend()
    
    # Temperature (linear scale, normalized)
    axes[1, 0].plot(years_millions, temperature, label="Temperature", color="red", linewidth=2)
    axes[1, 0].set_xlabel("Time (millions of years)")
    axes[1, 0].set_ylabel("Temperature (°C)")
    axes[1, 0].set_title("Temperature Evolution")
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].axhline(y=14.8, color='orange', linestyle='--', label='Target (14.8°C)')
    axes[1, 0].legend()
    
    # Biodiversity and Conflict
    ax2 = axes[1, 1]
    ax2.plot(years_millions, biodiversity, label="Biodiversity", color="purple", linewidth=2)
    ax2_twin = ax2.twinx()
    ax2_twin.plot(years_millions, conflict, label="Conflict", color="darkred", linewidth=2, linestyle='--')
    ax2.set_xlabel("Time (millions of years)")
    ax2.set_ylabel("Biodiversity Index", color="purple")
    ax2_twin.set_ylabel("Conflict Level", color="darkred")
    ax2.set_title("Biodiversity and Conflict Over Time")
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc='upper left')
    ax2_twin.legend(loc='upper right')
    
    if path:
        fig.savefig(path.replace('.png', '_2d.png'))
    else:
        plt.show()


def plot_history_3d(history: list[dict], path: str | None = None) -> None:
    """Generate 3D visualization of simulation history.
    
    Shows the relationship between population, GDP, and temperature over time.
    
    Args:
        history: List of world state snapshots
        path: Optional file path to save figure
    """
    if not history:
        print("No history to plot")
        return
    
    years = np.array([record["year"] for record in history])
    population = np.array([record["human_population"] for record in history])
    gdp = np.array([record["human_gdp"] for record in history])
    temperature = np.array([record["temperature_c"] for record in history])
    
    # Normalize for better 3D visualization
    pop_normalized = population / (np.max(population) + 1e-9) if np.max(population) > 0 else population
    gdp_normalized = gdp / (np.max(gdp) + 1e-9) if np.max(gdp) > 0 else gdp
    temp_normalized = (temperature - np.min(temperature)) / (np.max(temperature) - np.min(temperature) + 1e-9)
    
    # Create 3D surface plot
    fig = plt.figure(figsize=(14, 10))
    ax = fig.add_subplot(111, projection='3d')
    
    # Sample every Nth point for cleaner visualization
    sample_rate = max(1, len(history) // 50)
    indices = np.arange(0, len(history), sample_rate)
    
    x_data = pop_normalized[indices]
    y_data = gdp_normalized[indices]
    z_data = temp_normalized[indices]
    
    # Create scatter plot with color gradient
    scatter = ax.scatter(x_data, y_data, z_data, 
                        c=np.arange(len(x_data)), 
                        cmap='viridis', 
                        s=100, 
                        alpha=0.6,
                        edgecolors='k',
                        linewidth=0.5)
    
    # Add connecting lines
    ax.plot(x_data, y_data, z_data, 'b-', alpha=0.3, linewidth=1)
    
    # Labels and formatting
    ax.set_xlabel("Population (normalized)", fontsize=12, labelpad=10)
    ax.set_ylabel("GDP (normalized)", fontsize=12, labelpad=10)
    ax.set_zlabel("Temperature (normalized)", fontsize=12, labelpad=10)
    ax.set_title("3D Evolution: Population, GDP, and Temperature", fontsize=14, pad=20)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax, pad=0.1, shrink=0.8)
    cbar.set_label("Time Progression", fontsize=10)
    
    # Adjust viewing angle
    ax.view_init(elev=25, azim=45)
    
    if path:
        fig.savefig(path.replace('.png', '_3d.png'), dpi=150, bbox_inches='tight')
    else:
        plt.show()
    
    plt.close()


def plot_detailed_analysis(history: list[dict], path: str | None = None) -> None:
    """Generate detailed analysis plots with proper scaling and normalization.
    
    Args:
        history: List of world state snapshots
        path: Optional file path to save figure
    """
    if not history:
        print("No history to plot")
        return
    
    years = np.array([record["year"] for record in history])
    population = np.array([record["human_population"] for record in history])
    gdp = np.array([record["human_gdp"] for record in history])
    temperature = np.array([record["temperature_c"] for record in history])
    
    # Convert years for readability
    years_millions = years / 1_000_000
    
    # Create figure with multiple analysis views
    fig = plt.figure(figsize=(16, 12))
    
    # 1. Year vs Population
    ax1 = plt.subplot(2, 3, 1)
    ax1.semilogy(years_millions, population, 'b-', linewidth=2)
    ax1.set_xlabel("Time (Mya)")
    ax1.set_ylabel("Population (log scale)")
    ax1.set_title("Population Evolution")
    ax1.grid(True, alpha=0.3)
    
    # 2. Year vs GDP
    ax2 = plt.subplot(2, 3, 2)
    ax2.semilogy(years_millions, gdp + 1, 'g-', linewidth=2)
    ax2.set_xlabel("Time (Mya)")
    ax2.set_ylabel("GDP (log scale)")
    ax2.set_title("GDP Evolution")
    ax2.grid(True, alpha=0.3)
    
    # 3. Year vs Temperature
    ax3 = plt.subplot(2, 3, 3)
    ax3.plot(years_millions, temperature, 'r-', linewidth=2)
    ax3.set_xlabel("Time (Mya)")
    ax3.set_ylabel("Temperature (°C)")
    ax3.set_title("Temperature Evolution")
    ax3.grid(True, alpha=0.3)
    
    # 4. Population vs GDP
    ax4 = plt.subplot(2, 3, 4)
    ax4.loglog(population + 1, gdp + 1, 'o-', markersize=3, alpha=0.6)
    ax4.set_xlabel("Population (log scale)")
    ax4.set_ylabel("GDP (log scale)")
    ax4.set_title("Population-GDP Relationship")
    ax4.grid(True, alpha=0.3)
    
    # 5. Population vs Temperature
    ax5 = plt.subplot(2, 3, 5)
    ax5.scatter(population, temperature, c=years_millions, cmap='cool', s=30, alpha=0.6)
    ax5.set_xlabel("Population (log scale)")
    ax5.set_ylabel("Temperature (°C)")
    ax5.set_title("Population-Temperature Relationship")
    ax5.set_xscale('log')
    cbar = plt.colorbar(ax5.collections[0], ax=ax5)
    cbar.set_label("Time (Mya)")
    ax5.grid(True, alpha=0.3)
    
    # 6. Summary Statistics
    ax6 = plt.subplot(2, 3, 6)
    ax6.axis('off')
    
    stats_text = f"""
    Simulation Summary Statistics
    ─────────────────────────────
    Time span: {years_millions[0]:.1f} - {years_millions[-1]:.1f} Mya
    
    Population:
      Initial: {population[0]:,.0f}
      Final: {population[-1]:,.0f}
      Range: {np.min(population):,.0f} - {np.max(population):,.0f}
    
    GDP:
      Initial: {gdp[0]:,.0f}
      Final: {gdp[-1]:,.0f}
      Range: {np.min(gdp):,.0f} - {np.max(gdp):,.0f}
    
    Temperature:
      Initial: {temperature[0]:.2f}°C
      Final: {temperature[-1]:.2f}°C
      Range: {np.min(temperature):.2f} - {np.max(temperature):.2f}°C
    """
    
    ax6.text(0.05, 0.95, stats_text, transform=ax6.transAxes,
            fontsize=10, verticalalignment='top', fontfamily='monospace',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    
    if path:
        fig.savefig(path.replace('.png', '_detailed.png'), dpi=150, bbox_inches='tight')
    else:
        plt.show()
    
    plt.close()
