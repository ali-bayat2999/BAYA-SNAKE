import pygame
import sys
import random

pygame.init()

WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("baya snake game")

clock = pygame.time.Clock()

BLACK = (15, 15, 20)
GREEN = (0, 220, 100)
RED = (255, 50, 50)
font = pygame.font.Font(None, 36)
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 72)



snake = [
    [300, 200],
    [280, 200],
    [260, 200]

]


 
direction = [CELL_SIZE, 0]



def spawn_food():
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)


        food_position = [x, y]


        if food_position not in snake:
            return food_position

food = spawn_food()
score = 0

def reset_game():
    global snake, direction, food, score


    snake = [
        [300, 200],
        [280, 200],
        [260, 200]

    ]


    direction = [CELL_SIZE, 0]


    score = 0
    food = spawn_food()


   


MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 120)

running = True


game_over = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_over:

                if event.key == pygame.K_r:
                    reset_game()
                    game_over = False


                elif event.key == pygame.K_ESCAPE:
                    running = False

                continue

            if event.key == pygame.K_UP and direction != [0, CELL_SIZE]:
                direction = [0, -CELL_SIZE]


            elif event.key == pygame.K_DOWN and direction != [0, -CELL_SIZE]:
                direction = [0, CELL_SIZE]


            elif event.key == pygame.K_LEFT and direction != [CELL_SIZE, 0]:
                direction = [-CELL_SIZE, 0]


            elif event.key == pygame.K_RIGHT and direction != [-CELL_SIZE, 0]:
                direction = [CELL_SIZE, 0]


        if event.type == MOVE_EVENT and not game_over:


            new_head = [
                snake[0][0] + direction[0],
                snake[0][1] + direction[1]

            ]


            if (
                new_head[0] < 0 or
                new_head[0] >= WIDTH or
                new_head[1] < 0 or
                new_head[1] >= HEIGHT

            ):
                game_over = True
                continue


            if new_head in snake:
                game_over = True
                continue

            

            if new_head == food:
                snake.insert(0, new_head)
                score += 10
                food = spawn_food()

            else:
                snake.insert(0, new_head)
                snake.pop()

    screen.fill(BLACK)


    score_text = font.render(f"score: {score}", True, GREEN)

    screen.blit(score_text, (10, 10))


    for segment in snake:
        pygame.draw.rect(
            screen,
            GREEN,
            (segment[0], segment[1], CELL_SIZE - 2, CELL_SIZE - 2),
            border_radius=4

        )


    pygame.draw.rect(
        screen,
        RED,
        (food[0], food[1], CELL_SIZE - 2, CELL_SIZE - 2),
        border_radius=5

    )

    if game_over:


        title = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        final_score = font.render(
            f"Final Score: {score}",
            True,
            GREEN

        )

        restart_text = font.render(
            "press R to restart",
            True,
            (255, 255, 255)

        )


        screen.blit(
            title,
            (WIDTH // 2 - title.get_width() // 2, 110)

        )


        screen.blit(
            final_score,
            (WIDTH // 2 - final_score.get_width() // 2, 190)

        )


        screen.blit(
            restart_text,
            (WIDTH // 2 - restart_text.get_width() // 2, 250)

        )
        


    pygame.display.flip()


    clock.tick(60)





