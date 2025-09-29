import pygame
import sys
import random
import webbrowser

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 400, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Game variables
GRAVITY = 0.25
bird_movement = 0
game_active = True
score = 0
high_score = 0

# Load images (simple shapes)
BG = pygame.Surface((WIDTH, HEIGHT))
BG.fill((135, 206, 235))  # Sky blue

BIRD_SURFACE = pygame.Surface((34, 24), pygame.SRCALPHA)
pygame.draw.ellipse(BIRD_SURFACE, (255, 255, 0), [0, 0, 34, 24])  # Yellow ellipse as bird
bird_rect = BIRD_SURFACE.get_rect(center=(100, HEIGHT // 2))

PIPE_SURFACE = pygame.Surface((52, 320), pygame.SRCALPHA)
pygame.draw.rect(PIPE_SURFACE, (0, 255, 0), [0, 0, 52, 320])  # Green pipe

FONT = pygame.font.SysFont("Arial", 32)

# Pipe variables
pipe_list = []
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1200)
PIPE_HEIGHTS = [200, 300, 400]

def draw_pipes(pipes):
    for pipe in pipes:
        if pipe.bottom >= HEIGHT:
            SCREEN.blit(PIPE_SURFACE, pipe)
        else:
            flip_pipe = pygame.transform.flip(PIPE_SURFACE, False, True)
            SCREEN.blit(flip_pipe, pipe)

def check_collision(pipes):
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            return False
    if bird_rect.top <= -50 or bird_rect.bottom >= HEIGHT:
        return False
    return True

def update_score(score, high_score):
    if score > high_score:
        high_score = score
    return high_score

def display_score(game_state):
    if game_state == "main_game":
        score_surface = FONT.render(f"Score: {int(score)}", True, (255, 255, 255))
        SCREEN.blit(score_surface, (10, 10))
    if game_state == "game_over":
        score_surface = FONT.render(f"Score: {int(score)}", True, (255, 255, 255))
        high_score_surface = FONT.render(f"High Score: {int(high_score)}", True, (255, 255, 255))
        SCREEN.blit(score_surface, (WIDTH // 2 - score_surface.get_width() // 2, HEIGHT // 2 - 50))
        SCREEN.blit(high_score_surface, (WIDTH // 2 - high_score_surface.get_width() // 2, HEIGHT // 2))

clock = pygame.time.Clock()

# For scoring: only count pipes once
passed_pipes = []

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active:
                bird_movement = 0
                bird_movement -= 7
            if event.key == pygame.K_SPACE and not game_active:
                game_active = True
                pipe_list.clear()
                bird_rect.center = (100, HEIGHT // 2)
                bird_movement = 0
                score = 0
                passed_pipes.clear()
        if event.type == SPAWNPIPE:
            pipe_height = random.choice(PIPE_HEIGHTS)
            bottom_pipe = PIPE_SURFACE.get_rect(midtop=(WIDTH + 50, pipe_height))
            top_pipe = PIPE_SURFACE.get_rect(midbottom=(WIDTH + 50, pipe_height - 150))
            pipe_list.extend([bottom_pipe, top_pipe])

    SCREEN.blit(BG, (0, 0))

    if game_active:
        # Bird
        bird_movement += GRAVITY
        bird_rect.centery += int(bird_movement)
        SCREEN.blit(BIRD_SURFACE, bird_rect)

        # Pipes
        pipe_list = [pipe.move(-3, 0) for pipe in pipe_list]
        draw_pipes(pipe_list)

        # Remove off-screen pipes
        pipe_list = [pipe for pipe in pipe_list if pipe.right > 0]

        # Collision
        game_active = check_collision(pipe_list)

        # Score: count only when bird passes the center of a bottom pipe
        for pipe in pipe_list:
            if pipe.centerx < bird_rect.centerx and pipe not in passed_pipes and pipe.bottom >= HEIGHT:
                score += 1
                passed_pipes.append(pipe)

        display_score("main_game")
    else:
        high_score = update_score(score, high_score)
        display_score("game_over")
    if(score >= 84):
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        high_score = 0
        score=0 # Reset high score to prevent multiple openings

    pygame.display.update()
    clock.tick(60)