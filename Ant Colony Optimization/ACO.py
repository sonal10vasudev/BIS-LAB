
import random

# 1. INPUT DISTANCE MATRIX
distance = [
    [0,  10, 15, 20],
    [10, 0,  35, 25],
    [15, 35, 0,  30],
    [20, 25, 30, 0]
]

n = len(distance)

# 2. ACO PARAMETERS
NUM_ANTS = 10
ITERATIONS = 50

ALPHA = 1
BETA = 2
EVAPORATION = 0.5
Q = 100

# 3. INITIALIZE PHEROMONES
pheromone = [[1 for j in range(n)]
             for i in range(n)]

best_route = None
best_distance = float('inf')

# 4. ACO ALGORITHM
for iteration in range(ITERATIONS):

    all_routes = []

    for ant in range(NUM_ANTS):

        # Choose random starting city
        start = random.randint(0, n - 1)

        route = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        # Construct route
        while unvisited:

            current = route[-1]
            probabilities = []

            for city in unvisited:

                tau = pheromone[current][city]
                eta = 1 / distance[current][city]

                probability = (tau ** ALPHA) * (eta ** BETA)

                probabilities.append(probability)

            total = sum(probabilities)

            probabilities = [
                p / total for p in probabilities
            ]

            next_city = random.choices(
                unvisited, weights=probabilities, k=1
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        # Return to starting city
        route.append(start)

        # Calculate route distance
        total_distance = 0

        for i in range(len(route) - 1):
            total_distance += distance[route[i]][route[i + 1]]

        all_routes.append((route, total_distance))

        # Update best route
        if total_distance < best_distance:
            best_distance = total_distance
            best_route = route[:]

    # 5. PHEROMONE EVAPORATION
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - EVAPORATION)

    # 6. PHEROMONE DEPOSITION
    for route, cost in all_routes:

        deposit = Q / cost

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit


# 7. DISPLAY RESULT
print("Best Route:")

print(" -> ".join("City " + str(c + 1)
                 for c in best_route))

print("Minimum Distance:", best_distance)
