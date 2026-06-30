# """
# """Assignment Problem solver  internship Task .-

# Implement every function marked TODO. Do NOT use SciPy.

from __future__ import annotations
from itertools import permutations

import numpy as np


# BRUTE FORCE
def solve_brute_force(profit: np.ndarray) -> tuple[list[int], int]:
    

    n = len(profit)  #size of profit array
    best = 0         #not any best value yet.
    ans = []         #empty list for best assignment storing

    for p in permutations(range(n)): # check for possible iteraton outerloop r,row

        total = 0             #Current permutation total profit.

        for i in range(n):   #inner loop for coloumns 
            total += profit[i][p[i]]

        if total > best:   # check current permutation
            best = total  #update value of total to best 
            ans = list(p)  # permutation convert into list[]
 
    return ans, best     #value return from fucntion


# COST MATRIX 
def to_cost_matrix(profit: np.ndarray) -> np.ndarray: #define func with parameter profit matrxix and also return

    max_profit = profit.max()  #find max value of matrix
    cost_matrix = max_profit - profit # profit matrix into cost matricx
    return cost_matrix  #return new matrix


# HUNGARIAN 
def solve_hungarian(profit: np.ndarray) -> tuple[list[int], int]:

    cost = to_cost_matrix(profit)  #profit matrix into new cost matrix update
    n = len(cost)       #size of row of cost matrix

    # Row reduction
    for i in range(n):
        cost[i] -= cost[i].min()

    # Column reduction
    for j in range(n):
        cost[:, j] -= cost[:, j].min()

    # Simple greedy assignment
    assignment = [-1] * n
    used_cols = set()  #tracking for unique value

    for i in range(n):
        for j in range(n):
            if cost[i][j] == 0 and j not in used_cols:
                assignment[i] = j
                used_cols.add(j)
                break

    total_profit = sum(profit[i][assignment[i]] for i in range(n)) #calculate the total profit of final assignment

    return assignment, total_profit


# VERIFY
def verify(trials: int = 1000, max_n: int = 7) -> None:  # fun declare with iteratio size,max row,row siz

    for _ in range(trials):

        n = np.random.randint(2, max_n + 1)  # create random row number 2 to 7
        profit = np.random.randint(0, 20, size=(n, n)) # elemet limit 0 to 20, matrix size nxn

        _, brute_total = solve_brute_force(profit)    #function called
        _, hungarian_total = solve_hungarian(profit)   #

        assert brute_total == hungarian_total, f"Mismatch!\n{profit}" #checking value of both function

    print("All tests passed successfully!")


if __name__ == "__main__":

    P = np.array([
        [9, 11, 14],
        [6, 15, 13],
        [12, 13, 6],
    ])

    print(solve_brute_force(P))
    print(solve_hungarian(P))


