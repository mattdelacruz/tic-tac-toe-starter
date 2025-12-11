import random
import os
import argparse

class tic_tac_toe:
    def __init__(self, size=3, difficulty="medium"):
        self.size = size
        self.playing_board = self.create_board(" ")
        self.moves_count = 0
        self.row_sums = [0] * self.size
        self.col_sums = [0] * self.size
        self.diag_sum = 0
        self.anti_diag_sum = 0
        max_num = size * size
        self.cell_width = len(str(max_num)) # Calculate the cell width based on the length of the largest possible number
        self.difficulty = difficulty

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def create_board(self, holder):
        return [[holder for _ in range(self.size)] for _ in range(self.size)]

    def print_board(self, board):
        self.clear_screen()

        if not board or not board[0]:
            print("Empty board.")
            return

        horizontal_border = "+" + ("-" * (self.cell_width + 1) + "+") * self.size

        print(horizontal_border)
        for i, row in enumerate(board):
            display_row = []
            for j, cell in enumerate(row):
                if cell == " ":
                    num = i * self.size + j + 1
                    display_row.append(f"{num:^{self.cell_width}}")
                else:
                    display_row.append(f"{cell:^{self.cell_width}}")
            print("|" + " |".join(display_row) + " |")
            print(horizontal_border)

    def number_to_position(self, num):
        if not (1 <= num <= self.size * self.size):
            raise ValueError("Invalid number!")
        row = (num - 1) // self.size
        col = (num - 1) % self.size
        return row, col

    def is_position_empty(self, num):
        row, col = self.number_to_position(num)
        return self.playing_board[row][col] == " "

    def update_board(self, position, icon):
        x, y = position
        if x < 0 or x >= self.size or y < 0 or y >= self.size:
            raise ValueError("Invalid position!")
        if self.playing_board[x][y] != " ":
            raise ValueError("Position occupied!")
        self.playing_board[x][y] = icon

    def update_line_sums(self, position, additive):
        x, y = position
        self.row_sums[x] += additive
        self.col_sums[y] += additive
        if x == y:
            self.diag_sum += additive
        if x + y == self.size - 1:
            self.anti_diag_sum += additive

    def check_winner(self, position, additive):
        x, y = position
        win_value = self.size if additive > 0 else -self.size
        if self.row_sums[x] == win_value:
            return True
        if self.col_sums[y] == win_value:
            return True
        if x == y and self.diag_sum == win_value:
            return True
        if x + y == self.size - 1 and self.anti_diag_sum == win_value:
            return True
        return False
    
    def make_move(self, position, additive, icon):
        self.update_board(position, icon)
        self.update_line_sums(position, additive)
        self.moves_count += 1
        self.print_board(self.playing_board)
        if self.check_winner(position, additive):
            print(f"Player {icon} wins!")
            exit()
        if self.moves_count == self.size * self.size:
            print("It's a draw!")
            exit()

    def adversary_blocking_move(self, position):
        # Adversary would check if the player is about to win and block them
        if self.row_sums[position[0]] == self.size - 1:
            # Block the row
            for col in range(self.size):
                if self.playing_board[position[0]][col] == " ":
                    self.make_move((position[0], col), additive=-1, icon="O")
                    return True
        if self.difficulty == "hard" or self.difficulty == "hell":
            if self.col_sums[position[1]] == self.size - 1:
                # Block the column
                for row in range(self.size):
                    if self.playing_board[row][position[1]] == " ":
                        self.make_move((row, position[1]), additive=-1, icon="O")
                        return True
        if self.difficulty == "hell":
            if position[0] == position[1] and self.diag_sum == self.size - 1:
                # Block the main diagonal
                for i in range(self.size):
                    if self.playing_board[i][i] == " ":
                        self.make_move((i, i), additive=-1, icon="O")
                        return True
            if position[0] + position[1] == self.size - 1 and self.anti_diag_sum == self.size - 1:
                # Block the anti diagonal
                for i in range(self.size):
                    j = self.size - 1 - i
                    if self.playing_board[i][j] == " ":
                        self.make_move((i, j), additive=-1, icon="O")
                        return True
        return False
    
    def adversary_play(self, position):
        if self.difficulty in ["medium", "hard", "hell"]:
            if self.adversary_blocking_move(position):
                return
        # Easy difficulty, no blocking, just a random move
        while True:
            row = random.randrange(self.size)
            col = random.randrange(self.size)
            if self.playing_board[row][col] == " ":
                self.make_move((row, col), additive=-1, icon="O")
                return

    def play(self):
        self.clear_screen()
        self.print_board(self.playing_board)
        while True:
            try:
                user_input = input(f"Pick a number (1-{self.size*self.size}): ")
                num = int(user_input.strip())
                if not self.is_position_empty(num):
                    print("That position is already taken!")
                    continue
                position = self.number_to_position(num)
                self.make_move(position, additive=1, icon="X")
                self.adversary_play(position)
            except ValueError as e:
                if "invalid literal" in str(e):
                    print("Please enter a valid integer!")
                else:
                    print(e)
            except Exception:
                print(e)
                print("Invalid input! Use a single number shown on the board.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=3, help="Size of the Tic Tac Toe board (default: 3)")
    parser.add_argument("--difficulty", type=str, choices=["easy", "medium", "hard", "hell"], default="medium", help="Difficulty level of the adversary (default: medium)")
    args = parser.parse_args()
    game = tic_tac_toe(size=args.size, difficulty=args.difficulty)
    game.play()