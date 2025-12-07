# Artificial-Bee-Colony-Swarm-Intelligence-
This was a mid-semester project of Artificial Intelligence

Problem: Function Optimization using Artificial Bee Colony Algorithm

Scenario:
We are optimizing a mathematical function (minimizing its value) using the Artificial Bee Colony (ABC) algorithm, inspired by the foraging behavior of honey bees. The goal is to find the best (minimum) value of a given objective function—in this case, the Sphere Function—within a defined search range.

The Sphere Function is commonly used as a benchmark in optimization problems:
f(x)=∑_(i=1)^n x_i^2

It has a global minimum at x=0, where f(x)=0.
This makes it ideal for testing optimization algorithms like ABC.
Type of Intelligence Used: Swarm Intelligence
The Artificial Bee Colony (ABC) algorithm is an example of Swarm Intelligence, a branch of Computational Intelligence within Artificial Intelligence (AI).
Swarm Intelligence is based on the collective behavior of decentralized, self-organized systems found in nature — such as bird flocks, fish schools, and insect colonies.

In ABC:
	Each bee acts as an agent.
	The colony’s collective decision-making emerges from simple local rules (communication and adaptation).
	This leads to intelligent global behavior without a central controller.

Step 1: Initialization
Parameters:
	Food Sources (Population Size): 20
	Problem Dimensions: 2 (x, y)
	Iterations: 100
	Abandonment Limit (Scout Trigger): 10
	Search Bounds: [-5, +5]
Each food source represents a candidate solution — a 2D point within the range [-5, 5].

Initialization Example:
	Food Source 1: [3.2, -1.5] → Fitness = 3.2² + (-1.5)² = 12.49
	Food Source 2: [-4.8, 2.0] → Fitness = 27.04
	… (20 total sources)
At this stage, all bees have random solutions (like scouts finding initial flowers).

Step 2: Fitness Evaluation
The objective function (Sphere) is used to evaluate each solution’s “nectar quality.”
Lower function values = better nectar = better fitness.
"fitness"(x)=1/(1+f(x))

So smaller f(x)means higher fitness. This helps the colony identify promising areas of the search space.

Step 3: Employed Bees Phase
Each employed bee explores around its food source (solution) to find a new, possibly better one.
A random neighbor k≠iis chosen, and a new position is generated as:
v_ij=x_ij+ϕ_ij (x_ij-x_kj)

where ϕ_ij∈[-1,1].
If the new solution is better, it replaces the old one (greedy selection). Otherwise, the trial counter increases.

Step 4: Onlooker Bees Phase
Onlooker bees choose food sources based on their quality (fitness).
Selection probability is proportional to the nectar amount:
P_i=(1/(1+f_i))/(∑_j 1/(1+f_j))

Better food sources attract more onlookers, increasing the chance of improvement.
This mimic how real bees recruit others to rich flower patches.

Step 5: Scout Bees Phase
If a food source hasn’t improved after a certain limit (10 trials), it is abandoned, and the bee becomes a scout, discovering a new random source.
This introduces exploration, preventing the algorithm from getting stuck in local minima.
Example:
If Source #4 stagnates for 10 trials → new random position in [-5, 5] generated.
Step 6: Iteration and Convergence
Over 100 iterations, the colony cooperatively searches for the global minimum.
Each phase balances exploration (scouts) and exploitation (employed/onlookers).

Progress example (best fitness per generation):
Iteration	Best Fitness
1	12.40
10	3.57
25	0.92
50	0.08
100	0.0003

Result:
	Best Solution Found: [0.002, -0.001]
	Best Fitness Value: ≈ 0.000005
Why ABC Fits This Problem
Strength	Explanation
Swarm Intelligence Based	The algorithm mimics the collective foraging behavior of honey bees, where local decisions and cooperation lead to global optimization.
Exploration & Exploitation Balance	Employed and onlooker bees refine existing solutions, while scout bees ensure diversity.
No Gradient Needed	Works even for non-differentiable, noisy, or complex functions.
Global Search Ability	ABC avoids getting trapped in local minima better than basic random search or hill-climbing.
Simple Yet Effective	Fewer control parameters make it easier to implement and tune compared to other algorithms like Genetic Algorithms.
