from typing import Dict


def compute_error(predicted: float, actual: float) -> float:
    if actual == 0:
        return abs(predicted)
    return abs(predicted - actual) / actual


def population_error(predicted: float, actual: float) -> float:
    return compute_error(predicted, actual)


def gdp_error(predicted: float, actual: float) -> float:
    return compute_error(predicted, actual)


def climate_error(predicted_temperature: float, actual_temperature: float) -> float:
    return compute_error(predicted_temperature, actual_temperature)


def aggregate_error(errors: Dict[str, float]) -> float:
    return sum(errors.values()) / len(errors)
