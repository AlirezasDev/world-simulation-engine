"""Unit tests for world simulation engine."""

import unittest
from world_simulation.simulator import WorldSimulator
from world_simulation.world_state import create_initial_world_state


class TestWorldSimulator(unittest.TestCase):
    """Test cases for WorldSimulator class."""

    def setUp(self) -> None:
        """Initialize simulator for each test."""
        self.simulator = WorldSimulator()

    def test_initialization(self) -> None:
        """Test that simulator initializes with all systems."""
        self.assertIsNotNone(self.simulator.physics)
        self.assertIsNotNone(self.simulator.bio)
        self.assertIsNotNone(self.simulator.social)
        self.assertIsNotNone(self.simulator.economy)
        self.assertEqual(len(self.simulator.history), 0)

    def test_initial_world_state(self) -> None:
        """Test initial world state creation."""
        state = create_initial_world_state()
        self.assertIsNotNone(state.year)
        self.assertGreater(state.human_population, 0)
        self.assertIsNotNone(state.temperature_c)
        self.assertGreater(state.biodiversity_index, 0)

    def test_single_step(self) -> None:
        """Test that a single step completes without errors."""
        state = create_initial_world_state()
        initial_population = state.human_population
        
        self.simulator.step(state, dt_years=1_000_000)
        
        # State should have changed
        self.assertEqual(len(self.simulator.history), 1)
        self.assertIsNotNone(self.simulator.history[0])

    def test_short_run(self) -> None:
        """Test a short simulation run."""
        final_state = self.simulator.run(
            start_year=-1_000_000,
            end_year=0,
            step_years=100_000
        )
        
        self.assertIsNotNone(final_state)
        self.assertEqual(final_state.year, 0)
        self.assertGreater(len(self.simulator.history), 0)

    def test_evaluate_returns_dict(self) -> None:
        """Test that evaluate method returns proper error dictionary."""
        final_state = self.simulator.run(
            start_year=-1_000_000,
            end_year=0,
            step_years=100_000
        )
        
        errors = self.simulator.evaluate(final_state)
        
        self.assertIsInstance(errors, dict)
        self.assertIn("population", errors)
        self.assertIn("gdp", errors)
        self.assertIn("climate", errors)
        self.assertIn("aggregate_error", errors)

    def test_population_metric_structure(self) -> None:
        """Test that population metrics have expected structure."""
        final_state = self.simulator.run(
            start_year=-1_000_000,
            end_year=0,
            step_years=100_000
        )
        
        errors = self.simulator.evaluate(final_state)
        pop_metric = errors["population"]
        
        self.assertIn("actual", pop_metric)
        self.assertIn("expected", pop_metric)
        self.assertIn("error", pop_metric)
        self.assertIsInstance(pop_metric["error"], float)
        self.assertGreaterEqual(pop_metric["error"], 0)

    def test_format_results(self) -> None:
        """Test that format_results produces readable output."""
        final_state = self.simulator.run(
            start_year=-1_000_000,
            end_year=0,
            step_years=100_000
        )
        
        errors = self.simulator.evaluate(final_state)
        output = self.simulator.format_results(final_state, errors)
        
        self.assertIsInstance(output, str)
        self.assertIn("SIMULATION METRICS", output)
        self.assertIn("Final World State", output)
        self.assertIn("Error Analysis", output)


class TestWorldState(unittest.TestCase):
    """Test cases for world state management."""

    def test_initial_state_snapshot(self) -> None:
        """Test that initial state can be snapshotted."""
        state = create_initial_world_state()
        snapshot = state.snapshot()
        
        self.assertIsInstance(snapshot, dict)
        self.assertIn("year", snapshot)
        self.assertIn("population", snapshot)


if __name__ == "__main__":
    unittest.main()
