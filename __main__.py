"""Entry point for running the world simulation as a module."""

import sys
from pathlib import Path

# Add parent directory to path for proper imports
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    from world_simulation.run_world_simulation import main
except ImportError:
    from run_world_simulation import main

if __name__ == "__main__":
    main()
