class CheckersGame:
    def __init__(self):
        self.board = self._initialize_board()
        self.current_player = 1  # 1 for black, 2 for white
        self.game_over = False
        self.winner = None

    def _initialize_board(self):
        board = [[0 for _ in range(8)] for _ in range(8)]
        # 初始化黑白棋子
        for row in range(3):
            for col in range(8):
                if (row + col) % 2 == 1:
                    board[row][col] = 1  # 黑棋
        for row in range(5, 8):
            for col in range(8):
                if (row + col) % 2 == 1:
                    board[row][col] = 2  # 白棋
        return board

    def make_move(self, start_pos, end_pos):
        sx, sy = start_pos
        ex, ey = end_pos
        
        # 检查移动是否合法
        if not self._is_valid_move(start_pos, end_pos):
            return False
        
        # 执行移动
        piece = self.board[sx][sy]
        self.board[sx][sy] = 0
        self.board[ex][ey] = piece
        
        # 检查是否有吃子
        if abs(sx - ex) == 2:
            capture_x = (sx + ex) // 2
            capture_y = (sy + ey) // 2
            self.board[capture_x][capture_y] = 0
        
        # 检查是否晋升为王
        if (piece == 1 and ex == 7) or (piece == 2 and ex == 0):
            self.board[ex][ey] = piece + 2  # 晋升为王
        
        # 切换玩家
        self.current_player = 3 - self.current_player
        
        return True

    def _is_valid_move(self, start_pos, end_pos):
        sx, sy = start_pos
        ex, ey = end_pos
        
        # 检查起始位置是否有棋子
        if self.board[sx][sy] == 0 or self.board[sx][sy] != self.current_player:
            return False
        
        # 检查目标位置是否为空
        if self.board[ex][ey] != 0:
            return False
        
        # 检查移动方向和距离
        dx, dy = ex - sx, ey - sy
        
        # 普通棋子移动规则
        if self.board[sx][sy] == 1:  # 黑棋只能向下
            if dx != 1 or abs(dy) != 1:
                return False
        elif self.board[sx][sy] == 2:  # 白棋只能向上
            if dx != -1 or abs(dy) != 1:
                return False
        
        # 吃子移动
        if abs(dx) == 2 and abs(dy) == 2:
            capture_x = (sx + ex) // 2
            capture_y = (sy + ey) // 2
            captured_piece = self.board[capture_x][capture_y]
            
            # 检查是否真的可以吃子
            if captured_piece == 0 or captured_piece == self.current_player:
                return False
        
        return True

    def print_board(self):
        for row in self.board:
            print(' '.join(map(str, row)))

def main():
    game = CheckersGame()
    while not game.game_over:
        game.print_board()
        try:
            start_x = int(input(f"Player {game.current_player}, enter start x: "))
            start_y = int(input(f"Player {game.current_player}, enter start y: "))
            end_x = int(input(f"Player {game.current_player}, enter end x: "))
            end_y = int(input(f"Player {game.current_player}, enter end y: "))
            
            if game.make_move((start_x, start_y), (end_x, end_y)):
                # 可以添加获胜条件检查
                pass
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Please enter valid coordinates.")

if __name__ == "__main__":
    main()