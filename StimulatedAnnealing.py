
import random
import math

def objective(x):
    return -(x - 5) ** 2 + 25


def simulated_annealing():

    current = random.uniform(0, 10)
    best = current

    temperature = 100
    cooling_rate = 0.95

    while temperature > 0.01:

        # Generate new neighbour
        new = current + random.uniform(-1, 1)

        # Keep solution within range
        new = max(0, min(10, new))

        # Calculate difference
        delta = objective(new) - objective(current)

        # Accept better solution
        if delta > 0:
            current = new

        # Sometimes accept worse solution
        else:
            probability = math.exp(delta / temperature)

            if random.random() < probability:
                current = new

        # Update best solution
        if objective(current) > objective(best):
            best = current

        # Reduce temperature
        temperature *= cooling_rate

    print("Best solution:", round(best, 4))
    print("Maximum value:", round(objective(best), 4))


simulated_annealing()
