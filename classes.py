import random as r

class Board:
    def __init__(self, dim_size: int, bombs: int):
        self.dim_size = dim_size
        self.bombs = bombs
        self.neighbors = {}
        self.has_bomb = set()
        self.board = None
        self.dug = set()
        
    def __str__(self):
        padding = 2
    
        col_headers = [str(i).center(padding) for i in range(self.dim_size)]
        header_list = [' ' * padding] + col_headers
        header_row = ' | '.join(header_list)
        
        separator_line = '-' * len(header_row)
        
        board_rows = [header_row, separator_line]

        for r in range(self.dim_size):
            row_header = str(r).center(padding)
            content_list = [row_header]
            
            if not self.board:
                content_list.extend([' ' * padding for _ in range(self.dim_size)])
            else:
                for c in range(self.dim_size):
                    cell_value = ' '
                    if (r, c) in self.dug or self.board[r][c] == 'f':
                        cell_value = str(self.board[r][c])
                    content_list.append(cell_value.center(padding))

            board_rows.append(' | '.join(content_list))
            board_rows.append(separator_line)
            
        return '\n'.join(board_rows)
        
    def create_board(self, first_move_row: int, first_move_col: int) -> list:
        '''
        Creates a board where each square is a 0, 
        a bomb or the number of bombs adjacent to it.
        Creates dictionary where the key is a tuple with
        the coordinates for a cell, and the values are the
        adjacent cells.
        
        Returns the board
        '''
        board = [[None for _ in range(self.dim_size)] for _ in range(self.dim_size)]
        bombs_added = 0
        while bombs_added < self.bombs:
            row = r.randint(0, self.dim_size - 1)
            col = r.randint(0, self.dim_size - 1)
            # Do not add a bomb to the user's first selected spot
            if (row, col) == (first_move_row, first_move_col):
                continue
            # Check if the board already contains a bomb before adding one
            if not board[row][col]:
                board[row][col] = '*' 
                self.has_bomb.add((row, col))
                bombs_added += 1        
        # Creates dictionary of neighbors and adds the number of adjacent bombs to each cell        
        for row in range(self.dim_size):
            for col in range(self.dim_size):
                self.get_neighbors(row, col)
                board[row][col] = self.count_adj_bombs(board, row, col)
             
        return board   
    
    def get_neighbors(self, row: int, col: int) -> None:
        '''
        Adds the cell as an entry to the self.neighbors dictionary
        and updates the value to be a list of all adjacent cells
        '''
        self.neighbors[(row, col)] = []
        # Iterating over neighboring cells
        # using max and min avoids indexing into invalid cells
        for adj_row in range(max(0, row - 1), min(row + 2, self.dim_size)):
            for adj_col in range(max(0, col - 1), min(col + 2, self.dim_size)):
                if (adj_row, adj_col) == (row, col):
                    continue
                
                self.neighbors[(row, col)].append((adj_row, adj_col))
                 
    def count_adj_bombs(self, board: list, row: int, col: int):
        '''
        Counts how many neighboring cells have a bomb
        
        Returns the number of neighbor cells with a bomb, or * if the current 
        cell is already a bomb
        '''
        if board[row][col] == '*':
            return '*'
        
        count = 0
        for adj_row, adj_col in self.neighbors[(row, col)]:
            if board[adj_row][adj_col] == "*":
                count += 1
                    
        return count
    
    
    def dig(self, row, col) -> None:
        '''
        Recursively reveals all cells surrounding 0 cells until we
        reach a cell with a bomb next to it
        '''
        
        # If the current cell is a number, we've reached a cell with a bomb
        # adjacent to it, so we want to stop digging.
        if isinstance(self.board[row][col], str) or self.board[row][col] > 0:
            return

        # Recursively call the function on each neighboring cell to reveal its
        # adjacent cells.
        for (adj_row, adj_col) in self.neighbors[(row, col)]:
            # Checking if we've already revealed the cell to avoid circular checks
            # Example of circular check: (0,1) -> (1,0) -> (0,1) -> (1,0)...
            if (adj_row, adj_col) not in self.dug:
                self.dug.add((adj_row, adj_col))
                self.dig(adj_row, adj_col)

    def has_won(self) -> bool:
        '''
        Returns True if the user has won and false otherwise
        '''
        return len(self.dug) == self.dim_size**2 - len(self.has_bomb)