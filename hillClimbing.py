import random
# Objective function to maximize
def objective_function(x):
    return -(x**2) + 10*x + 5  # Example: a quadratic function
# Generate neighbors by small adjustments
def get_neighbors(x, step=1):
    return [x + step, x - step]
# Hill Climbing Algorithm
def hill_climb(start, max_iterations=100):
    current = start
    for i in range(max_iterations):
        neighbors = get_neighbors(current)
        next_move = max(neighbors, key=objective_function)
        if objective_function(next_move) <= objective_function(current):
            break  # Local maximum reached
        current = next_move
    return current, objective_function(current)
# Example usage
start_point = random.randint(0, 10)
solution, value = hill_climb(start_point)
print(f"Best solution: {solution}, Objective value: {value}")
