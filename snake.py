import pygame
import sys
import random

pygame.init()

eat_sound = pygame.mixer.Sound("eat.mp3")
golden_sound = pygame.mixer.Sound("golden.mp3")
death_sound = pygame.mixer.Sound("death.wav")
pygame.mixer.music.load("background.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.3)

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

WHITE = (255, 255, 255)
RED = (225, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

SNAKE_SPEED = 15
snake_pos = [100, 50]
snake_body = [[100, 50], [90, 50], [80, 50]]
snake_direction = "RIGHT"
change_to = snake_direction

score = 0
WIN_SCORE = 87
lives = 3

invincible = False
power_up_time = 0
speed_boost_time = 0
snake_speed = SNAKE_SPEED

food_pos = [random.randrange(0, WIDTH // 10) * 10,
            random.randrange(0, HEIGHT // 10) * 10]
food_spawn = True

golden_apple_img = pygame.image.load("golden.png")
golden_apple_img = pygame.transform.scale(golden_apple_img, (16, 16))
golden_food_pos = [random.randrange(0, WIDTH // 10) * 10,
                   random.randrange(0, HEIGHT // 10) * 10]
golden_food_spawn = False
golden_food_timer = 0
golden_food_duration = 100
golden_next_spawn_time = random.randint(5000, 10000)
golden_last_spawn_tick = pygame.time.get_ticks()

paused = False

obstacles = []
OBSTACLE_COUNT = 5
OBSTACLE_COLOR = (139, 69, 19)
for _ in range(OBSTACLE_COUNT):
    obs_x = random.randrange(0, WIDTH // 10) * 10
    obs_y = random.randrange(0, HEIGHT // 10) * 10
    obstacles.append([obs_x, obs_y])

def main_menu():
    menu = True
    while menu:
        screen.fill(BLACK)
        font = pygame.font.SysFont('Arial', 50)
        title = font.render("SNAKE GAME", True, WHITE)
        screen.blit(title, (WIDTH // 2 - 150, HEIGHT // 2 - 100))
        
        font_small = pygame.font.SysFont('Arial', 30)
        play_text = font_small.render("Press P to Play", True, WHITE)
        quit_text = font_small.render("Press Q to Quit", True, WHITE)
        screen.blit(play_text, (WIDTH // 2 - 100, HEIGHT // 2 + 50))
        screen.blit(quit_text, (WIDTH // 2 - 100, HEIGHT // 2 + 100))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    menu = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

main_menu()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                change_to = "UP"
            elif event.key == pygame.K_DOWN:
                change_to = "DOWN"
            elif event.key == pygame.K_LEFT:
                change_to = "LEFT"
            elif event.key == pygame.K_RIGHT:
                change_to = "RIGHT"
            elif event.key == pygame.K_p:
                paused = True
            elif event.key == pygame.K_r:
                paused = False

    if paused:
        font = pygame.font.SysFont('Arial', 40)
        pause_text = font.render("PAUSED - Press R to Resume", True, (255, 255, 0))
        screen.blit(background, (0, 0))
        screen.blit(pause_text, (WIDTH // 2 - 200, HEIGHT // 2 - 20))
        pygame.display.update()
        continue

    if change_to == "UP" and snake_direction != "DOWN":
        snake_direction = "UP"
    if change_to == "DOWN" and snake_direction != "UP":
        snake_direction = "DOWN"
    if change_to == "LEFT" and snake_direction != "RIGHT":
        snake_direction = "LEFT"
    if change_to == "RIGHT" and snake_direction != "LEFT":
        snake_direction = "RIGHT"

    if snake_direction == "UP":
        snake_pos[1] -= 10
    elif snake_direction == "DOWN":
        snake_pos[1] += 10
    elif snake_direction == "LEFT":
        snake_pos[0] -= 10
    elif snake_direction == "RIGHT":
        snake_pos[0] += 10

    snake_body.insert(0, list(snake_pos))

    if snake_pos == food_pos:
        score += 1
        eat_sound.play()
        while True:
            food_pos = [random.randrange(0, WIDTH // 10) * 10,
                        random.randrange(0, HEIGHT // 10) * 10]
            if food_pos not in obstacles and food_pos not in snake_body:
                break
    else:
        snake_body.pop()

    current_tick = pygame.time.get_ticks()
    if not golden_food_spawn and current_tick - golden_last_spawn_tick >= golden_next_spawn_time:
        while True:
            golden_food_pos = [random.randrange(0, WIDTH // 10) * 10,
                               random.randrange(0, HEIGHT // 10) * 10]
            if golden_food_pos not in obstacles and golden_food_pos not in snake_body:
                break
        golden_food_spawn = True
        golden_food_timer = 0
        golden_last_spawn_tick = current_tick
        golden_next_spawn_time = random.randint(5000, 10000)

    if golden_food_spawn:
        golden_food_timer += 1
        if golden_food_timer >= golden_food_duration:
            golden_food_spawn = False
            golden_food_timer = 0

    if snake_pos == golden_food_pos and golden_food_spawn:
        score += 5
        golden_food_spawn = False
        golden_sound.play()
        power_up_time = 60
        speed_boost_time = 60
        snake_speed = 30
        invincible = True
        golden_last_spawn_tick = current_tick

    if power_up_time > 0:
        power_up_time -= 1
    else:
        invincible = False

    if speed_boost_time > 0:
        speed_boost_time -= 1
    else:
        snake_speed = SNAKE_SPEED

    if snake_pos[0] < 0:
        if invincible:
            snake_pos[0] = WIDTH - 10
        else:
            death_sound.play()
            lives -= 1
    elif snake_pos[0] >= WIDTH:
        if invincible:
            snake_pos[0] = 0
        else:
            death_sound.play()
            lives -= 1
    if snake_pos[1] < 0:
        if invincible:
            snake_pos[1] = HEIGHT - 10
        else:
            death_sound.play()
            lives -= 1
    elif snake_pos[1] >= HEIGHT:
        if invincible:
            snake_pos[1] = 0
        else:
            death_sound.play()
            lives -= 1

    if lives <= 0:
        font = pygame.font.SysFont('Arial', 50)
        game_over_text = font.render("GAME OVER", True, RED)
        screen.blit(game_over_text, (WIDTH // 2 - 130, HEIGHT // 2 - 25))
        pygame.display.update()
        pygame.time.delay(2000)
        pygame.quit()
        sys.exit()

    if not invincible:
        for obs in obstacles:
            if snake_pos == obs:
                death_sound.play()
                lives -= 1
                snake_pos = [100, 50]
                snake_body = [[100, 50], [90, 50], [80, 50]]
                snake_direction = "RIGHT"
                change_to = "RIGHT"
                pygame.time.delay(1000)
        for block in snake_body[1:]:
            if snake_pos == block:
                death_sound.play()
                lives -= 1
                snake_pos = [100, 50]
                snake_body = [[100, 50], [90, 50], [80, 50]]
                snake_direction = "RIGHT"
                change_to = "RIGHT"
                pygame.time.delay(1000)

    if score >= WIN_SCORE:
        font = pygame.font.SysFont('Arial', 50)
        win_text = font.render("YOU WIN", True, (0, 0, 128))
        screen.blit(win_text, (WIDTH // 2 - 120, HEIGHT // 2 - 25))
        pygame.display.update()
        pygame.time.delay(3000)
        pygame.quit()
        sys.exit()

    screen.blit(background, (0, 0))

    for obs in obstacles:
        pygame.draw.rect(screen, OBSTACLE_COLOR, pygame.Rect(obs[0], obs[1], 10, 10))

    SNAKE_BLUE = (31, 81, 255)
    for block in snake_body:
        color = (255, 255, 255) if invincible and (pygame.time.get_ticks() // 100) % 2 == 0 else SNAKE_BLUE
        pygame.draw.ellipse(screen, color, pygame.Rect(block[0], block[1], 10, 10))

    pygame.draw.rect(screen, GREEN, pygame.Rect(food_pos[0], food_pos[1], 10, 10))
    
    if golden_food_spawn:
        if golden_food_timer >= golden_food_duration - 20:
            if (golden_food_timer // 2) % 2 == 0:
                screen.blit(golden_apple_img, (golden_food_pos[0], golden_food_pos[1]))
        else:
            screen.blit(golden_apple_img, (golden_food_pos[0], golden_food_pos[1]))

    font = pygame.font.SysFont('Arial', 25)
    score_surface = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_surface, (10, 10))
    lives_surface = font.render(f"Lives: {lives}", True, WHITE)
    screen.blit(lives_surface, (WIDTH - 90, 10))

    pygame.display.update()
    clock.tick(snake_speed)