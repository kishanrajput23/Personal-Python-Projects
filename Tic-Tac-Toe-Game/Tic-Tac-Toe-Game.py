#Implementation of Two Player Tic-Tac-Toe game in Python.

''' We will make the board using dictionary 
    in which keys will be the location(i.e : top-left,mid-right,etc.)
    and initialliy it's values will be empty space and then after every move 
    we will change the value according to player's choice of move. '''

theBoard = {'7': ' ' , '8': ' ' , '9': ' ' ,
            '4': ' ' , '5': ' ' , '6': ' ' ,
            '1': ' ' , '2': ' ' , '3': ' ' }

board_keys = [key for key in theBoard]

''' We will have to print the updated board after every move in the game and 
    thus we will make a function in which we'll define the printBoard function
    so that we can easily print the board everytime by calling this function. '''

def printBoard(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])

#lets define a win function in order not to write it all over again when checking who won.
def win_message(winner):
    printBoard(theBoard)
    print("\nGame Over.\n")                
    print(f" **** {winner} won. ****")
    
# Now we'll write the main function which has all the gameplay functionality.
def game():

    turn = 'X'
    count = 0

    # The positions match a number pad: 7 8 9 on top, 4 5 6 in the middle, 1 2 3 at the bottom.
    while True:
        printBoard(theBoard)

        move = input(f"It's your turn, {turn}. Move to which place (1-9)? ").strip()

        if move not in theBoard:
            print("Please enter a number from 1 to 9.")
            continue

        if theBoard[move] == ' ':
            theBoard[move] = turn
            count += 1
        else:
            print("That place is already filled.")
            continue

        # Now we will check if player X or O has won,for every move after 5 moves. 
        if count >= 5:
            if theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ': # across the top
                win_message(turn)              
                break
            elif theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ': # across the middle
                win_message(turn) 
                break
            elif theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ': # across the bottom
                win_message(turn) 
                break
            elif theBoard['1'] == theBoard['4'] == theBoard['7'] != ' ': # down the left side
                win_message(turn) 
                break
            elif theBoard['2'] == theBoard['5'] == theBoard['8'] != ' ': # down the middle
                win_message(turn) 
                break
            elif theBoard['3'] == theBoard['6'] == theBoard['9'] != ' ': # down the right side
                win_message(turn) 
                break 
            elif theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ': # diagonal
                win_message(turn) 
                break
            elif theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ': # diagonal
                win_message(turn) 
                break 

        # If neither X nor O wins and the board is full, we'll declare the result as 'tie'.
        if count == 9:
            printBoard(theBoard)
            print("\nGame Over.\nIt's a Tie!!")
            break

        # Now we have to change the player after every move.
        if turn == 'X':
            turn = 'O'
        else:
            turn = 'X'        
    
    # Now we will ask if player wants to restart the game or not.
    restart = input("Do you want to play again? (y/n) ")
    if restart in ('y', 'Y'):  
        for key in board_keys:
            theBoard[key] = " "

        game()

if __name__ == "__main__":
    game()
