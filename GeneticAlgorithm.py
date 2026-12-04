import random
from random import randint
from typing import List, Tuple

Genome = List[int]
Population = List[Genome]

def generate_genome(m: int, n: int) -> Genome:
    total_elements = m * n
    return random.sample(range(1, total_elements + 1), total_elements)

def generate_population(size: int, m: int, n: int) -> Population: 
    return [generate_genome(m, n) for _ in range(size)]

def selection(population: Population, m: int, n: int) -> Population:
    costs = [grid_cost_calculation(genome, m, n) for genome in population]
    max_cost = max(costs) + 1
    weights = [max_cost - cost for cost in costs]
    
    if sum(weights) == 0:
        weights = [1] * len(population)
        
    return random.choices(
        population=population,                          
        weights=weights,
        k=2     
    )

def find_best_individual(population: Population, m: int, n: int) -> Tuple[Genome, float]: 
    best_genome = population[0]
    best_cost = grid_cost_calculation(best_genome, m, n)
    for genome in population[1:]:
        cost = grid_cost_calculation(genome, m, n)
        if cost < best_cost:
            best_cost = cost
            best_genome = genome
    return best_genome, best_cost

def ordered_crossover(parenta: Genome, parentb: Genome) -> Tuple[Genome, Genome]:
    
    length = len(parenta)
    if length < 2:
        return parenta.copy(), parentb.copy()

    p1 = randint(0, length - 2)
    p2 = randint(p1 + 1, length - 1)

    child1 = [None] * length
    child2 = [None] * length

    child1[p1:p2] = parenta[p1:p2]
    child2[p1:p2] = parentb[p1:p2]

    def fill_child(child, parent):
        pointer = p2
        for i in range(length):
            parent_index = (p2 + i) % length
            item = parent[parent_index]
            if item not in child:
                if child[pointer] is not None:
                    while child[pointer] is not None:
                        pointer = (pointer + 1) % length
                child[pointer] = item
                pointer = (pointer + 1) % length
        return child

    fill_child(child1, parentb)
    fill_child(child2, parenta)
    
    return child1, child2

def swap_mutation(genome: Genome, probab: float = 0.1) -> Genome:
    length = len(genome)
    if random.random() < probab:
        i, j = randint(0, length - 1), randint(0, length - 1)
        genome[i], genome[j] = genome[j], genome[i]
    return genome



def grid_cost_calculation(genome: Genome, m: int, n: int) -> float:
    cost = 0.0
    for r in range(m):
        for c in range(n):
            index = r * n + c
            value = genome[index]
            neighbor_values = []

            if r - 1 >= 0:
                neighbor_values.append(genome[(r - 1) * n + c])
            
            if r + 1 < m:
                neighbor_values.append(genome[(r + 1) * n + c])
            
            if c - 1 >= 0:
                neighbor_values.append(genome[r * n + (c - 1)])

            if c + 1 < n:
                neighbor_values.append(genome[r * n + (c + 1)])

            if neighbor_values:
                avg_val = sum(neighbor_values) / len(neighbor_values)
                cost += abs(value - avg_val)
                
    return cost  

def run_genetic_algorithm(m: int, n: int, generations: int = 100, pop_size: int = 100) -> Tuple[Genome, float]:
    population = generate_population(pop_size, m, n)
    best_genome, best_cost = find_best_individual(population, m, n)

    for _ in range(generations):
        new_population = [best_genome]  

        while len(new_population) < pop_size:
            parents = selection(population, m, n)
            c1, c2 = ordered_crossover(parents[0], parents[1])
            c1 = swap_mutation(c1)
            c2 = swap_mutation(c2)
            new_population.append(c1)
            if len(new_population) < pop_size:
                new_population.append(c2)

        population = new_population
        current_best, current_cost = find_best_individual(population, m, n)
        
        if current_cost < best_cost:
            best_genome = current_best
            best_cost = current_cost

    return best_genome, best_cost

def format_grid_output(genome: Genome, m: int, n: int) -> str:
    rows = []
    for r in range(m):
        row_elements = []
        for c in range(n):
            row_elements.append(str(genome[r * n + c]))
        rows.append(",".join(row_elements))
    return "\n".join(rows)

try:
    M = int(input("Enter value for M (rows): "))
    N = int(input("Enter value for N (columns): "))
except ValueError:
    print("Please enter valid integers for M and N.")
    exit(1)

print(f"\nRunning Genetic Algorithm for M={M}, N={N}...")
best_sol, best_cost = run_genetic_algorithm(M, N)

format_sol = format_grid_output(best_sol, M, N)

print("\n--- Final Solution Grid ---")
print(format_sol)
print(f"\nTotal Cost: {best_cost}")
