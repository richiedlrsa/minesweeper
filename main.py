from classes import Board

def main_loop(current_game):
    while not current_game.has_won():
        print(current_game)
        
        try:
            row, col = input(f'Please enter a number between 0-{current_game.dim_size - 1} for the row and column respectively (e.g., 0,0): ').split(',')
            row, col = int(row.strip()), int(col.strip())
            
            if not 0 <= row < current_game.dim_size or not 0 <= col < current_game.dim_size:
                raise ValueError
        except ValueError:
            print('Invalid entry. Please try again.')
            continue
        
        if current_game.board[row][col] == '*':
            break
        elif (row, col) in current_game.dug:
            print('Position already revealed.')
        else:
            current_game.dug.add((row, col))
            current_game.dig(row, col)
    
    
    if current_game.has_won():
        print('You have won, nicely done!')
        print()
        print(current_game)
    else:
        current_game.dug.update(current_game.has_bomb)
        print('You lose :(')
        print()
        print(current_game)
    

if __name__ == '__main__':
    difficulty = input('Please enter a difficutly (Easy, Medium, Hard): ')
    while difficulty.lower() not in ['easy', 'medium', 'hard']:
        print('Invalid entry.')
        difficulty = input('Please enter a difficutly (Easy, Medium, Hard): ')
    
    if difficulty == 'easy':
        dim_size = 9
        bombs = 10
    elif difficulty == 'medium':
        dim_size = 16
        bombs = 40
    else:
        dim_size = 30
        bombs = 99
    
    current_game = Board(dim_size, bombs)
    main_loop(current_game)