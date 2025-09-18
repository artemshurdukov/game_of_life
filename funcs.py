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