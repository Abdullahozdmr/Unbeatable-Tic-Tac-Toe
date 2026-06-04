import sys
import pygame
import numpy as np

pygame.init()

# Colors
white = (255, 255, 255)     # default
gray = (128, 128, 128)      # draw
red = (255, 0, 0)           # lose
green = (0, 255, 0)         # win
black = (0, 0, 0)           # background

# Sizes
width = 450
height = 450
line_width = 12
board_rows = 3
board_cols = 3
cell_size = width // board_rows
circle_radius = cell_size // 3
circle_width = 20
cross_width = 20
text_font = pygame.font.SysFont(None, 100)

# Screen
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Tic Tac Toe AI")
screen.fill(black)

board = np.zeros((board_rows, board_cols))


# Function to draw the grid lines 2 horizontals, 2 verticals
def draw_lines(color=white):    # lines will be white by default
    for i in range(1, board_rows):
        pygame.draw.line(screen, color, (0, cell_size * i), (width, cell_size * i), line_width)
        pygame.draw.line(screen, color, (cell_size * i, 0), (cell_size * i, height), line_width)


# Function to draw player's figures (X or O)
def draw_figures(color=white):
    for row in range(board_rows):
        for col in range(board_cols):
            if board[row][col] == 1:
                pygame.draw.circle(screen, color, (int(col * cell_size + cell_size // 2), int(row * cell_size + cell_size // 2)), circle_radius, circle_width)
            elif board[row][col] == 2:
                pygame.draw.line(screen, color, (col * cell_size + cell_size // 4, row * cell_size + cell_size // 4), (col * cell_size + 3 * cell_size // 4, row * cell_size + 3 * cell_size // 4), cross_width)
                pygame.draw.line(screen, color, (col * cell_size + cell_size // 4, row * cell_size + 3 * cell_size // 4), (col * cell_size + 3 * cell_size // 4, row * cell_size + cell_size // 4), cross_width)


# Function to make a decision. ( assigning a cell to a player)
def mark_cell(row, col, player):
    board[row][col] = player


# Function to check if a cell is available
def available_cell(row, col):
    return board[row][col] == 0


# Function to check if board is full
def is_board_full(check_board=board):
    for row in range(board_rows):
        for col in range(board_cols):
            if check_board[row][col] == 0:
                return False
    return True


# Function to check if someone won
def check_win(player, check_board=board):
    for col in range(board_cols):
        if check_board[0][col] == player and check_board[1][col] == player and check_board[2][col] == player:
            return True
    for row in range(board_rows):
        if check_board[row][0] == player and check_board[row][1] == player and check_board[row][2] == player:
            return True

    if check_board[0][2] == player and check_board[1][1] == player and check_board[2][0] == player:
        return True
    if check_board[0][0] == player and check_board[1][1] == player and check_board[2][2] == player:
        return True


def minimax(minimax_board, depth, is_maximazing):
    if check_win(2, minimax_board):
        return float('inf')                     # Infinite reward for the best case
    elif check_win(1, minimax_board):
        return float('-inf')                    # (-) Infinite reward for the worst case
    elif is_board_full(minimax_board):
        return 0                                # Neutral reward for the draw  case (neither good nor bad)

    if is_maximazing:
        best_score = -10000
        for row in range(board_rows):
            for col in range(board_cols):
                if minimax_board[row][col] == 0:
                    minimax_board[row][col] = 2
                    score = minimax(minimax_board, depth + 1, False)        # Maximazing: Recursively searching for all possibilities
                    minimax_board[row][col] = 0
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = 10000
        for row in range(board_rows):
            for col in range(board_cols):
                if minimax_board[row][col] == 0:
                    minimax_board[row][col] = 1
                    score = minimax(minimax_board, depth + 1, True)         # Minimazing: Recursively searching for all possibilities
                    minimax_board[row][col] = 0
                    best_score = min(score, best_score)
        return best_score

def best_move():
    best_score = -10000
    move = (-1, -1)
    for row in range(board_rows):
        for col in range(board_cols):
            if board[row][col] == 0:
                board[row][col] = 2
                score = minimax(board, 0, False)
                board[row][col] = 0
                if score > best_score:
                    best_score = score
                    move = (row, col)
    if move != (-1, -1):
        mark_cell(move[0], move[1], 2)
        return True
    return False

def restart_game():
    screen.fill(black)
    draw_lines()
    for row in range(board_rows):
        for col in range(board_cols):
            board[row][col] = 0

def print_text(text, font, color, x, y):
    img = font.render(text, True, color, white)
    screen.blit(img, (x, y))
draw_lines()

player = 1
game_over = False

# Main Game Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouseX = event.pos[0] // cell_size
            mouseY = event.pos[1] // cell_size

            if available_cell(mouseY, mouseX):
                mark_cell(mouseY, mouseX, player)
                if check_win(player):
                    game_over = True
                player = player % 2 + 1         # Changing the player after a move if game is not over
                if not game_over:
                    if best_move():
                        if check_win(2):
                            game_over = True
                        player = player % 2 + 1
                if not game_over:
                    if is_board_full():
                        game_over = True


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()
                game_over = False
                player = 1
            if event.key == pygame.K_ESCAPE:
                sys.exit()


    if not game_over:
        draw_figures()
    else:
        if check_win(1):
            draw_figures(green)
            draw_lines(green)
            print_text("You won!", text_font, green, 90, 190)
        elif check_win(2):
            draw_figures(red)
            draw_lines(red)
            print_text("AI won!", text_font, red, 110, 190)
        else:
            draw_figures(gray)
            draw_lines(gray)
            print_text("Draw!", text_font, gray, 130, 190)

    pygame.display.update()
