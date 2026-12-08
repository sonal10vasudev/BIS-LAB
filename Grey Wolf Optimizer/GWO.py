
import random

# 1. PARAMETERS
N = 10
ITERATIONS = 50

LOWER = -10
UPPER = 10

# 2. FITNESS FUNCTION
def fitness(x):
    return x ** 2

# 3. INITIALIZE WOLVES
wolves = [
    random.uniform(LOWER, UPPER)
    for i in range(N)
]

# 4. GWO ALGORITHM
for iteration in range(ITERATIONS):

    # Sort wolves based on fitness
    wolves.sort(key=fitness)

    # Select alpha, beta and delta
    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    # Decrease a from 2 to 0
    a = 2 - (2 * iteration / ITERATIONS)

    new_wolves = []

    for wolf in wolves:

        # Alpha influence
        r1 = random.random()
        r2 = random.random()

        A1 = 2 * a * r1 - a
        C1 = 2 * r2

        D_alpha = abs(C1 * alpha - wolf)
        X1 = alpha - A1 * D_alpha

        # Beta influence
        r1 = random.random()
        r2 = random.random()

        A2 = 2 * a * r1 - a
        C2 = 2 * r2

        D_beta = abs(C2 * beta - wolf)
        X2 = beta - A2 * D_beta

        # Delta influence
        r1 = random.random()
        r2 = random.random()

        A3 = 2 * a * r1 - a
        C3 = 2 * r2

        D_delta = abs(C3 * delta - wolf)
        X3 = delta - A3 * D_delta

        # Update wolf position
        new_position = (X1 + X2 + X3) / 3

        # Keep within search range
        new_position = max(
            LOWER, min(UPPER, new_position)
        )

        new_wolves.append(new_position)

    wolves = new_wolves


# 5. FIND BEST WOLF
best_wolf = min(wolves, key=fitness)

print("Best Position:", best_wolf)
print("Minimum Fitness:", fitness(best_wolf))
