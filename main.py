from funcs import check_neighbors_for_alive, check_neighbors_for_dead, print_game_field
import os
from time import sleep

first_generation =   [
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,1,1,1,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0], 
]

print_game_field(first_generation)

for generation in range(10):
    now_dead = []
    now_live = []

    for i in range(len(first_generation)):
        for j in range((len(first_generation[i]))):
            element = first_generation[i][j]

            if (i == 0 or i == (len(first_generation) - 1)) or (j == 0 or j == (len(first_generation[i]) - 1)):
                continue
            else:
                if (element == 0):
                    if check_neighbors_for_dead(first_generation, i, j):
                        now_live.append((i, j))
                elif (element == 1):
                    if check_neighbors_for_alive(first_generation, i, j):
                        now_dead.append((i, j))
    
    for row, col in now_dead:
        first_generation[row][col] = 0               
    
    for row, col in now_live:
        first_generation[row][col] = 1 
    
    sleep(1)
    os.system('cls')
    print_game_field(first_generation)
                    
                    

