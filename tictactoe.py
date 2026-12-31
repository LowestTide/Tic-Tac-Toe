import pygame as py
from sys import exit
from random import randint

py.init()
font_size = 108
font = py.font.Font(None, font_size)

smaller_font = py.font.Font(None, font_size//2)
smallest_font = py.font.Font(None, font_size // 4)
tile_font_size = int(font_size * 1.55)
board_font_size = py.font.Font(None, tile_font_size)
font2 = py.font.Font(None, tile_font_size)


dark = {"board": "#19255C",
         "lines": "#EDEDEF",
         "background":"#14161F",
         "O":"#87CEEB",
         "X":"#FF7F50",
        "text":"#E8E8F0",
        "button":"#060606",
        "container": "#3C1C948B",
        "easy":"#004B2D",
        "medium":"#FBBC00",
        "hard":"#FC1616",
        "end_screen":"#AFAAFA"
         }
light = {
        "board": "#96A9FC",
         "lines": "#000000",
         "background":"#90A3DE",
         "O":"#2D3EF9",
         "X":"#FF5C50",
        "text":"#FFFFFF",
        "button":"#FEB230",
        "container": "#8D63FF8A",
        "easy":"#AFAAFA",
        "medium":"#AFAAFA",
        "hard":"#AFAAFA",
        "end_screen":"#AFAAFA"
}

def load_intro_screen(theme):

    placeholder = ""
    if theme == light: placeholder = "Dark Mode"
    else: placeholder = "Light Mode"
    
    screen.fill(theme["background"])

    global dark_mode_toggle_rect

    dark_mode_toggle = smallest_font.render(placeholder, True, theme["text"])
    dark_mode_toggle_rect = dark_mode_toggle.get_rect(topright = (screen_width - 50, 50))

    title_surf = font.render("Tic Tac Toe", True, theme["text"])
    intro_surf = smaller_font.render("Press space to begin!", True, theme["text"])

    title_rect = title_surf.get_rect(center = (screen_width // 2, screen_height // 5))
    intro_rect = intro_surf.get_rect(center = (screen_width // 2, screen_height// 1.7))

    screen.blit(title_surf, title_rect)
    screen.blit(intro_surf, intro_rect)
    screen.blit(dark_mode_toggle, dark_mode_toggle_rect)
    
     

def draw_board():
    global exit_button_rect
    line_width = 4
    screen.fill(theme["background"])

    exit_button = smallest_font.render('Exit', True, theme["text"])
    exit_button_rect = exit_button.get_rect(bottomleft = (50, screen_height - 50))

    
    board_surf = py.Surface((board_width, board_height), py.SRCALPHA)
    
    board_surf.fill(theme["board"])
    
    # py.draw.rect(screen, "#A7ABFF", board_rect, 0, 45)
    update_board(board_surf)
    screen.blit(exit_button, exit_button_rect)
    draw_board_lines(board_surf, board_width, board_height, line_width)
    screen.blit(board_surf, board_rect)
    
    
def draw_board_lines(surf, width, height, line_width):
    c = theme["lines"]
    py.draw.line(surf, c, (width//3, 0), (width//3, height), line_width)
    py.draw.line(surf, c, ((2 * width//3), 0), ((2 * width//3), height), line_width)
    py.draw.line(surf, c, (0, height//3), (width, height//3), line_width)
    py.draw.line(surf, c, (0, (2 * height //3)), (width, (2 * height // 3)), line_width)


def place_choice(choice, location):
    slots[location[1]][location[0]] = choice

def update_board(surf):
    cross = font2.render("X", True, theme["X"])
    circle = font2.render("O", True, theme["O"])
    for i in range(3):
        for j in range(3):
            
            if slots[i][j] == "X":
                mark_rect = cross.get_rect(center = (cell_size_width * (0.5 + j), cell_size_height * (0.5 + i)))
                surf.blit(cross, mark_rect)
            elif slots[i][j] == "O":
                mark_rect = circle.get_rect(center = (cell_size_width * (0.5 + j), cell_size_height * (0.5 + i)))
                surf.blit(circle, mark_rect)
            
def check_win(tiles):

    for _ in range(6):
        rec = 0
        iter = 0
        i = 0
        j = 0 
        while i < 3:
            if tiles[j][i] != '':
                if tiles[j][i] == tiles[j+1][i] == tiles[j+2][i]:
                    return True, tiles[j][i]
            else:
                rec = i + 1
            i += 1
            iter += 1
        while j < 3:
            if iter == 7 - rec:
                j += 1
                continue
            if tiles[j][i-3] != '':
                if tiles[j][i-3] == tiles[j][i-2] == tiles[j][i-1]:
                    return True, tiles[j][i-1]
            j += 1
    for _ in range(2):
        if tiles[0][0] != '':
            if tiles[0][0] == tiles[1][1] == tiles[2][2]:
                return True, tiles[0][0]

        if tiles[2][0] != '':
            if tiles[2][0] == tiles[1][1] == tiles[0][2]:
                return True, tiles[1][1]
    
    
    return False, "None"
        
def check_draw(tiles):
    for char in tiles:
        for c in char:
            if not c:
                return False
    result = check_win(slots)
    if result[0]:
        return False
    else: 
        return True    
def end_screen(verdict):
    global continue_button_rect
    screen.fill(theme["background"])
    

    button_width = 300
    button_height = 75
    
    continue_button = py.Surface((button_width, button_height))
    continue_button_rect = continue_button.get_rect(center=(screen_width // 2, screen_height // 1.4))

    continue_button.fill(theme["button"])

    game_over_surf = smallest_font.render("Continue", True, theme["text"])
    game_over_rect = game_over_surf.get_rect(center = (button_width //2, button_height//2) )

    message_surf = smallest_font.render(verdict, True, theme["text"])
    message_rect = message_surf.get_rect(center = (screen_width//2, screen_height * 0.32))


    continue_button.blit(game_over_surf, game_over_rect)
    screen.blit(continue_button, continue_button_rect)
    screen.blit(message_surf, message_rect)
    
    

slots = [['', '', ''] for i in range (3)]

def randomize_unit():
    num = randint(0, 1)
    if num: return "O", "X"
    else:  return "X", "O"
    

def computer_move(tiles, difficulty):

    def easy_move():
        empty_cells = []
        
        for i in range(3):
            for j in range(3):
                if not tiles[i][j]:
                    empty_cells.append((i, j))

        if len(empty_cells) <= 1: rand_move = 0
        else: rand_move = randint(0, len(empty_cells) -1 )
        return empty_cells[rand_move]
    
    if difficulty == "easy":
        result = easy_move()
        return result 

    elif difficulty == "med":
        s = 0

    else:
        s = 0

    return
def find_winning_moves(tiles, unit):
    copy = []
    winning_moves = []
    for row in tiles:
        copy.append(row.copy())
    
    for i in range(3):
        for j in range(3):
            return
    return copy



def draw_difficulty_menu():

    global easy_mode_button_rect, med_mode_button_rect, hard_mode_button_rect, container_rect

    font_size_1 = 32
    d_font = py.font.Font(None, font_size_1)
    d_text = d_font.render("Pick a difficulty", True, theme["text"])
    d_text_rect = d_text.get_rect(center = (container_width // 2, container_height // 4))
    
    container = py.Surface((container_width, container_height))
    container_rect = container.get_rect(center = (screen_width // 2, screen_height // 2))
    screen.fill(theme["background"])
    container.fill(theme['container'])

    easy_mode_button = py.Surface((container_width // 4, container_height // 6))
    easy_mode_button_rect = easy_mode_button.get_rect(center = (container_width // 5, container_height // 2))
    easy_mode_button.fill(theme["easy"])

    easy_mode_text = d_font.render("Easy", True, theme["text"])
    easy_mode_text_rect = easy_mode_text.get_rect(center = (container_width//8, container_height//12))

    med_mode_button = py.Surface((container_width // 4, container_height // 6))
    med_mode_button_rect = med_mode_button.get_rect(center = ( 2 * container_width // 4, container_height // 2))
    med_mode_button.fill(theme["medium"])

    med_mode_text = d_font.render("Medium", True, theme["text"])
    med_mode_text_rect = med_mode_text.get_rect(center = (container_width//8, container_height//12))

    hard_mode_button = py.Surface((container_width // 4, container_height // 6))
    hard_mode_button_rect = hard_mode_button.get_rect(center = ( 4 * container_width // 5, container_height // 2))
    hard_mode_button.fill(theme["hard"])

    hard_mode_text = d_font.render("Hard", True, theme["text"])
    hard_mode_text_rect = hard_mode_text.get_rect(center = (container_width//8, container_height//12))

    
    easy_mode_button.blit(easy_mode_text, easy_mode_text_rect)
    med_mode_button.blit(med_mode_text, med_mode_text_rect)
    hard_mode_button.blit(hard_mode_text, hard_mode_text_rect)
    container.blit(hard_mode_button, hard_mode_button_rect)
    container.blit(med_mode_button, med_mode_button_rect)
    container.blit(easy_mode_button, easy_mode_button_rect)
    container.blit(d_text, d_text_rect)
    screen.blit(container, container_rect)
    

screen_width = 750
screen_height = 750

container_width = 501
container_height = 200

board_width = int(screen_width * 3/4)
board_height = int(screen_height * 3/4)

cell_size_width = board_width // 3
cell_size_height = board_height // 3

board_rect = py.Rect(screen_width//2 - board_width//2, screen_height//2-board_height//2, board_width, board_height)

screen = py.display.set_mode((screen_width, screen_height))

clock = py.time.Clock()
py.display.set_caption('Tic Tac Toe')


# Variables 
turn = 1
game_started = False
game_over = not game_started
draw = False
unit_selection = True
intro = True
computer_unit = ''
player_unit = ''
dark_mode = True
choosing_difficulty = False
theme = {}
difficulty = ''
ready_at = 0
# Intro

while True:
    
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
            exit()
        if choosing_difficulty and intro:
            if event.type == py.MOUSEBUTTONDOWN:
                
                if easy_mode_button_rect.collidepoint((event.pos[0] - (screen_width //2 - container_width // 2 ), event.pos[1] - (screen_height // 2 - container_height // 2 ))):
                    difficulty = "easy"
                    choosing_difficulty = False
                    intro = False
                    game_started = True
                    
                elif med_mode_button_rect.collidepoint((event.pos[0] - container_rect.topleft[0], event.pos[1] - container_rect.topleft[1])):
                    choosing_difficulty = False
                    intro = False
                    game_started = True
                    difficulty = "med"
                    
                elif hard_mode_button_rect.collidepoint((event.pos[0] - container_rect.topleft[0], event.pos[1] - container_rect.topleft[1])):
                    difficulty = "hard"
                    choosing_difficulty = False
                    intro = False
                    game_started = True
 
        elif not game_started and intro:
            if (event.type == py.KEYDOWN and event.key == py.K_SPACE and game_over and intro):
                
                choosing_difficulty = True
                draw_difficulty_menu()

            elif event.type == py.MOUSEBUTTONDOWN:
                if dark_mode_toggle_rect.collidepoint(event.pos):
                    dark_mode = not dark_mode

        elif (not game_started) and game_over and (not intro):
            if (event.type == py.MOUSEBUTTONDOWN and continue_button_rect.collidepoint(event.pos)) or (event.type == py.KEYDOWN and event.key == py.K_SPACE):
                load_intro_screen(theme)
                slots = [['', '', ''] for _ in range (3)]
                game_started = False
                intro = True
                draw = False
        else:
            
            if event.type == py.MOUSEBUTTONDOWN:
                
                if board_rect.collidepoint(event.pos) and turn:
                    local_x = event.pos[0] - ( screen_width//2 - board_width // 2)
                    local_y = event.pos[1] - (screen_height - board_height) // 2
                    
                    x_index = local_x // cell_size_width
                    y_index = local_y // cell_size_height
                    
                    if not slots[y_index][x_index]:
                        place_choice(player_unit, (x_index, y_index))
                        turn = 0
                        draw = check_draw(slots)
                        ready_at = py.time.get_ticks() + 750
                        if check_win(slots)[0]:
                            turn = 1

                        # print(player_unit, "Player unit")

                elif exit_button_rect.collidepoint(event.pos):
                    load_intro_screen(theme)
                    slots = [['', '', ''] for i in range (3)]
                    game_started = False
                    intro = True
                    difficulty = ''
            
            draw = check_draw(slots)
                

    result = check_win(slots)
    if dark_mode: theme = dark
    else: theme = light
        

    if game_started:
        intro = False
        if unit_selection:
            if not turn:
                ready_at = py.time.get_ticks() + 750
            unit_selection = False
            player_unit, computer_unit = randomize_unit()

        draw_board()

        if not turn and not check_win(slots)[0] and not check_draw(slots):
            if py.time.get_ticks() >= ready_at:
                computer_choice = computer_move(slots, difficulty)
                x_ind, y_ind = computer_choice[0], computer_choice[1]
                place_choice(computer_unit, (y_ind, x_ind))
                turn = 1
                

        result = check_win(slots)
        draw = check_draw(slots)
        if result[0] or draw:
            ready_at = py.time.get_ticks() + 1000
            game_started = False
            game_over = True
            
    elif draw:
        if py.time.get_ticks() >= ready_at:
            end_screen("The game ended in a draw! Press 'Continue' or spacebar to try again.")
            game_over = True
    elif result[0]:
        if py.time.get_ticks() >= ready_at:

            winner = ""
            if result[1] == computer_unit: winner = "Computer"
            else: winner = "Player"

            end_screen(f"'{winner}' won the game! Press 'Continue' or spacebar to try again.")
            game_over = True
    else:
        if not choosing_difficulty:
            load_intro_screen(theme)
            unit_selection = True
            game_over = True
            intro = True
            turn = randint(0, 1)
        
    py.display.update()
    clock.tick(60)

