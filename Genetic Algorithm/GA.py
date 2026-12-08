
import random

# 1. PARAMETERS
POP_SIZE = 10
GENERATIONS = 20
MUTATION_RATE = 0.1
CHROMOSOME_LENGTH = 5

# 2. CREATE INITIAL POPULATION
def create_population():
    population = []

    for i in range(POP_SIZE):
        chromosome = [random.randint(0, 1)
                      for j in range(CHROMOSOME_LENGTH)]
        population.append(chromosome)

    return population


# 3. CONVERT BINARY TO DECIMAL
def decode(chromosome):
    binary = "".join(map(str, chromosome))
    return int(binary, 2)


# 4. FITNESS FUNCTION
def fitness(chromosome):
    x = decode(chromosome)
    return x * x


# 5. SELECTION
def selection(population):
    return random.choices(
        population,
        weights=[fitness(ch) for ch in population],
        k=2
    )


# 6. CROSSOVER
def crossover(p1, p2):
    point = random.randint(1, CHROMOSOME_LENGTH - 1)

    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]

    return child1, child2


# 7. MUTATION
def mutation(chromosome):
    for i in range(CHROMOSOME_LENGTH):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome


# 8. GENETIC ALGORITHM
population = create_population()

for generation in range(GENERATIONS):

    population.sort(key=fitness, reverse=True)

    new_population = [population[0][:]]  # Elitism

    while len(new_population) < POP_SIZE:

        p1, p2 = selection(population)

        child1, child2 = crossover(p1, p2)

        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.append(child1)

        if len(new_population) < POP_SIZE:
            new_population.append(child2)

    population = new_population


# 9. DISPLAY BEST SOLUTION
best = max(population, key=fitness)

print("Best Chromosome:", best)
print("Best X:", decode(best))
print("Maximum Fitness:", fitness(best))
