def check_neighbors_for_dead(matrix, row, col):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

    neighbors = []
    live_cells = 0
    
    for i, j in directions:
        element = matrix[row - j][col - i]
        
        neighbors.append(element)
        
    for i in neighbors:
        if i == 1:
            live_cells += 1
            
    if live_cells >= 3:
        return True
    
def check_neighbors_for_alive(matrix, row, col):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

    neighbors = []
    live_cells = 0
    
    for i, j in directions:
        element = matrix[row - j][col - i]
        
        neighbors.append(element)
        
    for i in neighbors:
        if i == 1:
            live_cells += 1
            
    if live_cells == 2 or live_cells == 3:
        return False
    else:
        return True
            
            
def print_game_field(matrix):
    print("")
    for i in matrix:
        print(i)
    

first_generation =   [
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,0,1,0,0,0,0],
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
        
    print_game_field(first_generation)
                    
                    

