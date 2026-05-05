"""Launches the world simulation from repository root with CLI support."""

import argparse
import logging
import sys
from pathlib import Path

try:
    from world_simulation.simulator import WorldSimulator
except ImportError:
    # Fallback for direct execution
    sys.path.insert(0, str(Path(__file__).parent.parent))
    from world_simulation.simulator import WorldSimulator


def setup_logging(verbose: bool = False) -> None:
    """Configure logging for the simulation."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(),
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the world simulation engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_world_simulation.py                          # Run with defaults
  python run_world_simulation.py --start -4500000000 --end 2026 --step 100000000
  python run_world_simulation.py --verbose                # Enable debug logging
        """
    )
    
    parser.add_argument(
        "--start",
        type=int,
        default=-4500000000,
        help="Start year for simulation (default: -4500000000)",
    )
    parser.add_argument(
        "--end",
        type=int,
        default=2026,
        help="End year for simulation (default: 2026)",
    )
    parser.add_argument(
        "--step",
        type=int,
        default=100000000,
        help="Step size in years (default: 100000000)",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose logging",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=None,
        help="Output file for simulation results (JSON format)",
    )
    
    args = parser.parse_args()
    
    setup_logging(verbose=args.verbose)
    logger = logging.getLogger(__name__)
    
    logger.info(
        f"Starting world simulation: {args.start} -> {args.end} (step: {args.step})"
    )
    
    try:
        simulator = WorldSimulator()
        final_state = simulator.run(
            start_year=args.start,
            end_year=args.end,
            step_years=args.step
        )
        
        logger.info("Simulation completed successfully")
        
        errors = simulator.evaluate(final_state)
        
        print("\n" + "="*60)
        print("SIMULATION RESULTS")
        print("="*60)
        print("\nFinal State:")
        print(final_state)
        print("\nEvaluation Errors:")
        print(errors)
        print("\n" + "-"*60)
        
        simulator.report()
        
        if args.output:
            logger.info(f"Saving results to {args.output}")
            # Results will be saved in future enhancement
        
        print("="*60)
        
    except Exception as e:
        logger.error(f"Simulation failed: {e}", exc_info=args.verbose)
        raise


if __name__ == "__main__":
    main()
