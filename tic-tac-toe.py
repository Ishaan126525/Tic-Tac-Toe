import random

def print_grid(array):
    print("             |    |    ")
    print(f"           {array[0]} | {array[1]}  | {array[2]}  ")
    print("         ____|____|____")
    print("             |    |    ")
    print(f"           {array[3]} | {array[4]}  | {array[5]}  ")
    print("         ____|____|____")
    print("             |    |    ")
    print(f"           {array[6]} | {array[7]}  | {array[8]}  ")
    print("             |    |    ")
def print_grid_pos():
    print("Positions : 0  1  2")
    print("            3  4  5")
    print("            6  7  8")
def winner_detection_algorithm(array):
    win_patterns = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in win_patterns:
        if array[a] == array[b] == array[c] != " ":
            return array[a]
    return None
def check_game_state(board, nums, user_symbol, comp_symbol):
    winner = winner_detection_algorithm(board)
    if winner == user_symbol:
        print("Hurray! You Win 🏆")
        return True
    if winner == comp_symbol:
        print("You lose and the computer wins 😔")
        return True
    if not nums:
        print("It's a draw 🤝")
        return True
    return False

# Arrays used in Tic-Ta-Toe Game
board = [" "," "," "," "," "," "," "," "," "]
nums = [i for i in range (0,9)]

# Game-Board Description
print("\nThe Tic-Tac-Toe Grid is shown below : ")
print_grid(board)
print("The below sequence is the position of each input - ")
print_grid_pos()

# Offering choices to the user
while True:
    first_move = input("Do you want to play first? (yes/no): ").lower()
    if first_move not in ["yes", "no"]:
        print("Invalid input, try again.")
    else:
        break
while True:
    user_symbol = input("Choose X or O: ").upper()
    if user_symbol not in ["X", "O"]:
        print("Invalid input, try again.")
    else:
        break

if (user_symbol == "X"):
    comp_symbol = "O"
else :
    comp_symbol = "X"

#Game-Starts
while True :
    if (first_move=="yes"):
        print_grid_pos()
        while True:
            try:
                move_num = int(input("Enter the position number where you want to make move : "))
                if move_num not in nums:
                    print("Invalid input, try again.")
                else:
                    break
            except ValueError:
                print("Invalid input, please enter a number.")

        board[move_num] = user_symbol
        nums.remove(move_num)
        print_grid(board)

        if check_game_state(board, nums, user_symbol, comp_symbol):
            break

        comp_move_num=random.choice(nums)
        board[comp_move_num] = comp_symbol
        nums.remove(comp_move_num)
        print("Showing computer moves : ")
        print_grid(board)

        if check_game_state(board, nums, user_symbol, comp_symbol):
            break
        
    else :
        print_grid_pos()

        comp_move_num=random.choice(nums)
        board[comp_move_num] = comp_symbol
        nums.remove(comp_move_num)
        print("Showing computer moves : ")
        print_grid(board)

        if check_game_state(board, nums, user_symbol, comp_symbol):
            break

        while True:
            move_num = int(input("Enter the position number where you want to make move : "))
            if move_num not in nums:
                print("Invalid input, try again.")
            else:
                break

        board[move_num] = user_symbol
        nums.remove(move_num)
        print_grid(board)

        if check_game_state(board, nums, user_symbol, comp_symbol):
            break

