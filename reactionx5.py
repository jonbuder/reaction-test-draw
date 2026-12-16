import math
import pygame
import time

# Initialize Pygame
pygame.init()

# Constants for screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
ROUNDS = 5

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (40, 100, 200)

TEXT_X = 200
GRAPH_CENTER = (600, 300)
GRAPH_RADIUS = 150

def draw_text(surface, text, color, position, font):
    """Render text to the specified surface."""
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=position)
    surface.blit(text_surface, text_rect)

def draw_graph(surface, reaction_times, font):
    """Draw one spoke per reaction, scaled to fit the graph."""
    scale_time = max(max(reaction_times, default=0), 0.001)
    for index, reaction_time in enumerate(reaction_times):
        angle = -math.pi / 2 + index * 2 * math.pi / ROUNDS
        length = GRAPH_RADIUS * reaction_time / scale_time
        end = (
            round(GRAPH_CENTER[0] + length * math.cos(angle)),
            round(GRAPH_CENTER[1] + length * math.sin(angle)),
        )
        pygame.draw.line(surface, BLUE, GRAPH_CENTER, end, 3)
    pygame.draw.circle(surface, BLACK, GRAPH_CENTER, 5)
    if reaction_times:
        draw_text(surface, f"{GRAPH_RADIUS}px = {scale_time:.3f}s", BLACK,
                  (GRAPH_CENTER[0], GRAPH_CENTER[1] + GRAPH_RADIUS + 35), font)

def main():
    # Create the display surface
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Reaction Time Test")

    # Set up a basic font for text rendering inside the main function
    font = pygame.font.SysFont(None, 48)
    instruction_font = pygame.font.SysFont(None, 32)
    graph_font = pygame.font.SysFont(None, 24)

    clock = pygame.time.Clock()
    state = "ready"
    state_start = time.perf_counter()
    signal_start = None
    reaction_times = []
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE
                  and state == "summary"):
                reaction_times.clear()
                state = "ready"
                state_start = time.perf_counter()
                signal_start = None
            elif (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE
                  and state == "signal" and signal_start is not None):
                reaction_times.append(time.perf_counter() - signal_start)
                state = "result"
                state_start = time.perf_counter()

        if not running:
            break

        if state == "ready" and time.perf_counter() - state_start >= 2:
            state = "signal"
        elif state == "result" and time.perf_counter() - state_start >= 2:
            if len(reaction_times) == ROUNDS:
                state = "summary"
            else:
                state = "ready"
                state_start = time.perf_counter()
                signal_start = None

        screen.fill(WHITE)
        if state == "ready":
            draw_text(screen, "Get Ready!", BLACK,
                      (TEXT_X, SCREEN_HEIGHT // 2 - 50), font)
        elif state in ("signal", "result"):
            draw_text(screen, "Press Space!", BLACK,
                      (TEXT_X, SCREEN_HEIGHT // 2), font)
            if state == "result":
                draw_text(screen, f"Reaction Time: {reaction_times[-1]:.3f}s", BLACK,
                          (TEXT_X, SCREEN_HEIGHT // 2 + 50), font)
        else:
            draw_text(screen, "Results", BLACK,
                      (TEXT_X, SCREEN_HEIGHT // 2 - 100), font)
            draw_text(screen, f"Min: {min(reaction_times):.3f}s", BLACK,
                      (TEXT_X, SCREEN_HEIGHT // 2 - 50), font)
            draw_text(screen, f"Max: {max(reaction_times):.3f}s", BLACK,
                      (TEXT_X, SCREEN_HEIGHT // 2), font)
            draw_text(screen, f"Average: {sum(reaction_times) / len(reaction_times):.3f}s", BLACK,
                      (TEXT_X, SCREEN_HEIGHT // 2 + 50), font)
            draw_text(screen, "Press Space to Play Again", BLACK,
                      (TEXT_X, SCREEN_HEIGHT // 2 + 125), instruction_font)

        draw_graph(screen, reaction_times, graph_font)
        pygame.display.flip()
        if state == "signal" and signal_start is None:
            signal_start = time.perf_counter()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
