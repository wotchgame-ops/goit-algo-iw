import random
import math

def sphere_function(x):
    return sum(xi ** 2 for xi in x)

def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    x = [random.uniform(b[0], b[1]) for b in bounds]
    for _ in range(iterations):
        neighbor = [min(max(xi + random.uniform(-0.1, 0.1), b[0]), b[1]) for xi, b in zip(x, bounds)]
        if func(neighbor) < func(x):
            if abs(func(neighbor) - func(x)) < epsilon:
                break
            x = neighbor
    return x, func(x)

def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    best = [random.uniform(b[0], b[1]) for b in bounds]
    best_value = func(best)
    for _ in range(iterations):
        candidate = [random.uniform(b[0], b[1]) for b in bounds]
        candidate_value = func(candidate)
        if candidate_value < best_value:
            if abs(best_value - candidate_value) < epsilon:
                break
            best, best_value = candidate, candidate_value
    return best, best_value

def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    x = [random.uniform(b[0], b[1]) for b in bounds]
    best_x = list(x)
    best_val = func(x)
    
    for i in range(iterations):
        temp *= cooling_rate
        if temp < epsilon:
            break
        neighbor = [min(max(xi + random.uniform(-0.5, 0.5), b[0]), b[1]) for xi, b in zip(x, bounds)]
        delta = func(neighbor) - func(x)
        if delta < 0 or random.random() < math.exp(-delta / temp):
            x = neighbor
            if func(x) < best_val:
                best_x = x
                best_val = func(x)
    return best_x, best_val

if __name__ == "__main__":
    bounds = [(-5, 5), (-5, 5)]

    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)
