import random
import os
import argparse

class tic_tac_toe:
    def __init__(self, size=3):
        self.size = size
        self.playing_board = self.create_board(" ")
        self.moves_count = 0
        self.row_sums = [0] * self.size
        self.col_sums = [0] * self.size
        self.diag_sum = 0
        self.anti_diag_sum = 0
        max_num = size * size
        self.cell_width = len(str(max_num)) # Calculate the cell width based on the length of the largest possible number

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

    def adversary_play(self):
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
                self.adversary_play()
            except ValueError as e:
                if "invalid literal" in str(e):
                    print("Please enter a valid integer!")
                else:
                    print(e)
            except Exception:
                print("Invalid input! Use a single number shown on the board.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=3, help="Size of the Tic Tac Toe board (default: 3)")
    args = parser.parse_args()
    game = tic_tac_toe(size=args.size)
    game.play()