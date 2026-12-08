
import random

# 1. PARAMETERS
NUM_PARTICLES = 10
ITERATIONS = 50

W = 0.5
C1 = 1.5
C2 = 1.5

# 2. INITIALIZE PARTICLES
positions = [random.uniform(-10, 10)
             for i in range(NUM_PARTICLES)]

velocities = [random.uniform(-1, 1)
              for i in range(NUM_PARTICLES)]

# 3. INITIALIZE PERSONAL BEST
pbest = positions[:]

pbest_values = [x**2 for x in positions]

# 4. INITIALIZE GLOBAL BEST
best_index = pbest_values.index(min(pbest_values))

gbest = pbest[best_index]


# 5. PSO ALGORITHM
for iteration in range(ITERATIONS):

    for i in range(NUM_PARTICLES):

        # Calculate fitness
        fitness = positions[i] ** 2

        # Update personal best
        if fitness < pbest_values[i]:
            pbest_values[i] = fitness
            pbest[i] = positions[i]

        # Update global best
        if pbest_values[i] < gbest**2:
            gbest = pbest[i]

        # Generate random values
        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocities[i] = (
            W * velocities[i]
            + C1 * r1 * (pbest[i] - positions[i])
            + C2 * r2 * (gbest - positions[i])
        )

        # Update position
        positions[i] = positions[i] + velocities[i]

        # Keep particles within the search range
        positions[i] = max(-10, min(10, positions[i]))


# 6. DISPLAY RESULT
print("Best Position:", gbest)
print("Minimum Value:", gbest ** 2)
