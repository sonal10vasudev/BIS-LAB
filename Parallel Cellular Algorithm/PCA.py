
import random

# 1. PARAMETERS
ROWS = 4
COLS = 4
ITERATIONS = 30

LOWER = -10
UPPER = 10

# 2. FITNESS FUNCTION
def fitness(x):
    return x ** 2


# 3. INITIALIZE GRID
grid = [
    [random.uniform(LOWER, UPPER)
     for j in range(COLS)]
    for i in range(ROWS)
]


# 4. FIND NEIGHBOURS
def get_neighbours(i, j):

    neighbours = []

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for di, dj in directions:

        ni = i + di
        nj = j + dj

        if 0 <= ni < ROWS and 0 <= nj < COLS:
            neighbours.append(grid[ni][nj])

    return neighbours


# 5. PARALLEL CELLULAR ALGORITHM
for iteration in range(ITERATIONS):

    # Store updated values separately
    new_grid = [row[:] for row in grid]

    for i in range(ROWS):
        for j in range(COLS):

            # Get neighbouring solutions
            neighbours = get_neighbours(i, j)

            # Find best neighbour
            best_neighbour = min(
                neighbours,
                key=fitness
            )

            # Compare with current cell
            if fitness(best_neighbour) < fitness(grid[i][j]):

                new_grid[i][j] = best_neighbour

            else:
                # Small random mutation
                new_value = grid[i][j] + random.uniform(-1, 1)

                new_value = max(
                    LOWER, min(UPPER, new_value)
                )

                if fitness(new_value) < fitness(grid[i][j]):
                    new_grid[i][j] = new_value

    # Update all cells together
    grid = new_grid


# 6. FIND BEST SOLUTION
best_solution = min(
    [value for row in grid for value in row],
    key=fitness
)

print("Final Grid:")

for row in grid:
    print(row)

print("\nBest Solution:", best_solution)
print("Minimum Fitness:", fitness(best_solution))
