import random


class tic_tac_toe:
    def __init__(self, size=3):
        self.size = size
        self.playing_board = self.create_board(" ")
        self.moves_count = 0
        self.row_sums = [0] * self.size
        self.col_sums = [0] * self.size
        self.diag_sum = 0  # Main diagonal (i == j)
        self.anti_diag_sum = 0  # Anti-diagonal (i + j == size - 1)

    def create_board(self, holder):
        return [[holder for _ in range(self.size)] for _ in range(self.size)]

    def print_board(self, board):
        if not board or not board[0]:
            print("Empty board.")
            return

        def print_horizontal_border():
            print("+" + ("-" * 3 + "+") * self.size)

        print_horizontal_border()
        for row in board:
            print(
                "| "
                + " | ".join(str(cell) if cell != " " else " " for cell in row)
                + " |"
            )
            print_horizontal_border()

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

    def adversary_play(self):
        while True:
            position = [random.randrange(self.size), random.randrange(self.size)]
            if self.playing_board[position[0]][position[1]] == " ":
                self.make_move(position, additive=-1, icon="O")
                return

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

    def play(self):
        self.print_board(self.playing_board)
        while True:
            try:
                user_input = input("Pick a position separated by a space, row column: ")
                position = list(map(int, user_input.split()))
                if len(position) != 2:
                    print("Exactly two numbers required!")
                    continue
                x, y = position
                if x < 0 or x >= self.size or y < 0 or y >= self.size:
                    print(f"Position must be between 0 and {self.size - 1}!")
                    continue
                if self.playing_board[x][y] != " ":
                    print("Position occupied!")
                    continue
                self.make_move(position, additive=1, icon="X")
                self.adversary_play()
            except ValueError:
                print("Invalid input, use integers separated by space!")


if __name__ == "__main__":
    game = tic_tac_toe(size=3)
    game.play()
