
import random

# 1. PARAMETERS
POP_SIZE = 10
GENERATIONS = 20
CHROMOSOME_LENGTH = 5
MUTATION_RATE = 0.1


# 2. INITIALIZE POPULATION
def create_population():

    population = []

    for i in range(POP_SIZE):

        chromosome = [
            random.randint(0, 1)
            for j in range(CHROMOSOME_LENGTH)
        ]

        population.append(chromosome)

    return population


# 3. GENE EXPRESSION
def gene_expression(chromosome):

    binary = "".join(map(str, chromosome))

    x = int(binary, 2)

    return x


# 4. FITNESS FUNCTION
def fitness(chromosome):

    x = gene_expression(chromosome)

    return x ** 2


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

    child = p1[:point] + p2[point:]

    return child


# 7. MUTATION
def mutation(chromosome):

    for i in range(CHROMOSOME_LENGTH):

        if random.random() < MUTATION_RATE:

            chromosome[i] = 1 - chromosome[i]

    return chromosome


# 8. GENE EXPRESSION ALGORITHM
population = create_population()

for generation in range(GENERATIONS):

    population.sort(key=fitness, reverse=True)

    # Preserve best chromosome
    new_population = [population[0][:]]

    while len(new_population) < POP_SIZE:

        p1, p2 = selection(population)

        child = crossover(p1, p2)

        child = mutation(child)

        new_population.append(child)

    population = new_population


# 9. DISPLAY RESULT
best = max(population, key=fitness)

print("Best Chromosome:", best)

print("Expressed Value:", gene_expression(best))

print("Maximum Fitness:", fitness(best))
