
import random
import math

# 1. PARAMETERS
N = 10
ITERATIONS = 50
PA = 0.25

LOWER = -10
UPPER = 10
STEP_SIZE = 0.5


# 2. FITNESS FUNCTION
def fitness(x):
    return x ** 2


# 3. LEVY FLIGHT
def levy_flight():
    u = random.gauss(0, 1)
    v = random.gauss(0, 1)

    step = u / (abs(v) ** (1 / 1.5) + 0.000001)

    return step


# 4. INITIALIZE NESTS
nests = [
    random.uniform(LOWER, UPPER)
    for i in range(N)
]

best_nest = min(nests, key=fitness)


# 5. CUCKOO SEARCH
for iteration in range(ITERATIONS):

    # Generate new solutions using Levy Flight
    for i in range(N):

        new_nest = nests[i] + STEP_SIZE * levy_flight()

        new_nest = max(LOWER, min(UPPER, new_nest))

        # Select a random nest
        j = random.randint(0, N - 1)

        # Replace if new solution is better
        if fitness(new_nest) < fitness(nests[j]):
            nests[j] = new_nest

    # Find current best nest
    current_best = min(nests, key=fitness)

    if fitness(current_best) < fitness(best_nest):
        best_nest = current_best

    # Abandon some nests and create new ones
    for i in range(N):

        if random.random() < PA:

            nests[i] = random.uniform(LOWER, UPPER)

    # Preserve the best solution
    worst_index = max(
        range(N),
        key=lambda i: fitness(nests[i])
    )

    nests[worst_index] = best_nest


# 6. DISPLAY RESULT
print("Best Solution:", best_nest)
print("Minimum Fitness:", fitness(best_nest))
