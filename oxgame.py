
import random 
matrix=[[" " for i in range(3)] for i in range(3)]
positions=[ i for i in range(9)]
is_done=False

def win(matrix, turn):
    win_positons = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0 ,3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]

    for win_pos in win_positons:
        v1i, v1j = win_pos[0] // 3, win_pos[0] % 3
        v2i, v2j = win_pos[1] // 3, win_pos[1] % 3
        v3i, v3j = win_pos[2] // 3, win_pos[2] % 3

        if matrix[v1i][v1j] == matrix[v2i][v2j] == matrix[v3i][v3j] == turn:
            return True
    return False

    
def visualize(matrix):
    for row in matrix:
        print(row) 

    print("\n\n")   

print("Humans   Coin: 'X'")
print("Computer Coin: 'O'")
visualize(matrix)


while not is_done:

    input_question = f"{positions} \nSelect from these positions: "
    
    human_pos = int(input(input_question))
    print(f"Human chooses: {human_pos}")
    positions.remove(human_pos)

    matrix[human_pos // 3][ human_pos % 3] = "X"
    visualize(matrix)

    
    if win(matrix, "X"):
        print("\n\n Human Wins")
        is_done = True
        break


    comp_pos = random.choice(positions)
    print(f"Computer chooses: {comp_pos}")

    matrix[comp_pos // 3][ comp_pos % 3] = "O"
    visualize(matrix)

    if win(matrix, "O"):
        print("\n\n Computer Wins")
        is_done = True



