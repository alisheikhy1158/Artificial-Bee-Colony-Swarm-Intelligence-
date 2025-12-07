import numpy as np
import matplotlib.pyplot as plt

# ===============================
# Artificial Bee Colony Algorithm
# ===============================

# Objective function (to minimize)
def objective_function(x):
    # Example: Sphere function (simple and smooth)
    return np.sum(x**2)

# Parameters
num_food_sources = 20      # Number of food sources (solutions)
num_dimensions = 2         # Number of variables (x, y)
num_iterations = 100       # Number of iterations
limit = 10                 # Abandonment limit for scout bee
lower_bound = -5
upper_bound = 5

# Initialize food sources randomly
food_sources = np.random.uniform(lower_bound, upper_bound, (num_food_sources, num_dimensions))
fitness = np.array([objective_function(x) for x in food_sources])
trial_counters = np.zeros(num_food_sources)

# Keep track of the best solution
best_solution = food_sources[np.argmin(fitness)]
best_fitness = np.min(fitness)
best_history = [best_fitness]

# =========================
# Start the ABC main loop
# =========================
for it in range(num_iterations):
    # ----- Employed Bees Phase -----
    for i in range(num_food_sources):
        # Pick another random food source
        k = np.random.randint(0, num_food_sources)
        while k == i:
            k = np.random.randint(0, num_food_sources)

        # Generate a new solution by modifying one dimension
        phi = np.random.uniform(-1, 1, num_dimensions)
        new_solution = food_sources[i] + phi * (food_sources[i] - food_sources[k])

        # Apply bounds
        new_solution = np.clip(new_solution, lower_bound, upper_bound)

        # Evaluate new solution
        new_fitness = objective_function(new_solution)

        # Greedy selection
        if new_fitness < fitness[i]:
            food_sources[i] = new_solution
            fitness[i] = new_fitness
            trial_counters[i] = 0
        else:
            trial_counters[i] += 1

    # ----- Onlooker Bees Phase -----
    prob = (1 / (1 + fitness)) / np.sum(1 / (1 + fitness))
    for _ in range(num_food_sources):
        i = np.random.choice(range(num_food_sources), p=prob)
        k = np.random.randint(0, num_food_sources)
        while k == i:
            k = np.random.randint(0, num_food_sources)

        phi = np.random.uniform(-1, 1, num_dimensions)
        new_solution = food_sources[i] + phi * (food_sources[i] - food_sources[k])
        new_solution = np.clip(new_solution, lower_bound, upper_bound)
        new_fitness = objective_function(new_solution)

        if new_fitness < fitness[i]:
            food_sources[i] = new_solution
            fitness[i] = new_fitness
            trial_counters[i] = 0
        else:
            trial_counters[i] += 1

    # ----- Scout Bees Phase -----
    for i in range(num_food_sources):
        if trial_counters[i] > limit:
            food_sources[i] = np.random.uniform(lower_bound, upper_bound, num_dimensions)
            fitness[i] = objective_function(food_sources[i])
            trial_counters[i] = 0

    # ----- Track the best solution -----
    current_best = np.min(fitness)
    if current_best < best_fitness:
        best_fitness = current_best
        best_solution = food_sources[np.argmin(fitness)]
    best_history.append(best_fitness)

# ===============================
# Print and Visualize the Results
# ===============================
print("Best solution found:", best_solution)
print("Best fitness value:", best_fitness)

plt.plot(best_history)
plt.title("Artificial Bee Colony Optimization")
plt.xlabel("Iteration")
plt.ylabel("Best Fitness (lower is better)")
plt.show()
