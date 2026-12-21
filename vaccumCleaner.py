from dataclasses import dataclass, field
from typing import List, Callable, Optional
import random

# ==============================
# Environment
# ==============================
@dataclass
class Environment:
    width: int
    height: int
    dirt_positions: List[tuple]  # (x, y) coordinates of dirt
    sensors: Callable[[int, int], List[str]]  # sensor function
    actuators: Callable[[int, int], List[str]]  # actuator function
    performance_measure: Callable[[int, int, List[str]], float]  # performance measure

    def __post_init__(self):
        # Ensure dirt is within bounds
        self.dirt_positions = [(x, y) for x, y in self.dirt_positions
                              if 0 <= x < self.width and 0 <= y < self.height]

# ==============================
# Sensors
# ==============================
def sensor_bumper(x: int, y: int) -> List[str]:
    """Returns ['BUMP'] if wall, else ['CLEAR']"""
    return ['BUMP'] if (x < 0 or y < 0 or x >= Environment.width or y >= Environment.height) else ['CLEAR']

def sensor_suck(x: int, y: int) -> List[str]:
    """Returns ['DIRTY'] if dirt, else ['CLEAN']"""
    return ['DIRTY'] if (x, y) in Environment.dirt_positions else ['CLEAN']

# ==============================
# Actuators
# ==============================
def actuator_move(x: int, y: int, action: str) -> bool:
    """Returns True if move is valid"""
    if action == 'LEFT':
        return 0 <= x - 1
    elif action == 'RIGHT':
        return 0 <= x + 1
    elif action == 'UP':
        return 0 <= y - 1
    elif action == 'DOWN':
        return 0 <= y + 1
    return False

def actuator_suck(x: int, y: int) -> bool:
    """Returns True if suction is valid"""
    return True  # always valid in this simple model

# ==============================
# Performance Measure
# ==============================
def perf_measure(x: int, y: int, sensor_readings: List[str]) -> float:
    """Counts remaining dirt; lower is better"""
    dirt_count = sum(1 for dx, dy in Environment.dirt_positions
                     if dx != x or dy != y)
    return dirt_count

# ==============================
# Environment Simulator
# ==============================
class VacuumWorld:
    def __init__(self, width: int, height: int, dirt_positions: List[tuple],
                 sensors: List[Callable], actuators: List[Callable],
                 perf_measure: Callable):
        self.env = Environment(width, height, dirt_positions, sensors[0], sensors[1], perf_measure)
        self.sensors = sensors
        self.actuators = actuators
        self.perf_measure = perf_measure
        self.agent_pos = (0, 0)
        self.step_count = 0

    def step(self, action: str) -> float:
        x, y = self.agent_pos
        # Apply actuator
        if not self.actuators[1](x, y, action):  # move actuator
            return self.perf_measure(x, y, self.sensors[0](x, y))
        x, y = self.agent_pos
        # Update position
        if action == 'LEFT':
            x -= 1
        elif action == 'RIGHT':
            x += 1
        elif action == 'UP':
            y -= 1
        elif action == 'DOWN':
            y += 1
        self.agent_pos = (x, y)
        # Read sensors
        sensor_readings = [self.sensors[0](x, y), self.sensors[1](x, y)]
        # Measure performance
        return self.perf_measure(x, y, sensor_readings)

    def run(self, actions: List[str]):
        total_perf = 0
        for action in actions:
            total_perf += self.step(action)
        return total_perf

# ==============================
# Example Usage
 [^1^] [^2^]
