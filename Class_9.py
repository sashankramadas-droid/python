#--------------Tic tac toe game---------------


TicTacToe = [1, 2, 3, 4, 5, 6, 7, 8, 9]

def display_board():
    print(TicTacToe[0], TicTacToe[1], TicTacToe[2])
    print(TicTacToe[3], TicTacToe[4], TicTacToe[5])
    print(TicTacToe[6], TicTacToe[7], TicTacToe[8])

display_board()
#----Plan-----
    # While loop till ALL the boarcd is X's and O's or 
    # any possible ways of winning are acheived
    #use loop over the range of 9. inside infinite while loop
    #take input from user. 
    #eg : plater=X, player=o
    #for in range(9):
    #  while True:
    #   p=int(input)
    #   if p >0 nad p <8:
     #     for i in tictaetoae:
     #         if i!=="o" or i!=="x":
     #               tiac[i]="X"
     #         else:
    #                print("cannot consider")
    #def win()
def winner(player):
    list1 = [
        [0, 1, 2],  
        [3, 4, 5],  
        [6, 7, 8],  
        [0, 3, 6],  
        [1, 4, 7],  
        [2, 5, 8],  
        [0, 4, 8],  
        [2, 4, 6]   
    ]

    for i in list1:
        if TicTacToe[i[0]] == player and TicTacToe[i[1]] == player and TicTacToe[i[2]] == player:
            return True
    return False


player = "X"
for i in range(9):
    while True:
        User_input1 = int(input(f"Enter the number on the grid you want to place {player} on player {player} : "))
        
        if User_input1 > 0 and User_input1 <= 9:
            if TicTacToe[User_input1-1] != "O" and TicTacToe[User_input1-1] != "X":
                TicTacToe[User_input1-1] = player
                display_board()
                break
            else:
                print("Invalid. Please input again")
        else:
            print("Invalid try again")

    if winner(player):
        print(f"Player {player} wins")
        break

    if player == "X":
        player = "O"
    elif player == "O":
        player = "X"



                    



