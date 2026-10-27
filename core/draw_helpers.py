import pygame


def draw_grid(
    screen: pygame.Surface,
    cell: int,
    color: tuple[int, int, int] = (40, 40, 50),
) -> None:
    width, height = screen.get_size()
    for x in range(0, width + 1, cell):
        pygame.draw.line(screen, color, (x, 0), (x, height))
    for y in range(0, height + 1, cell):
        pygame.draw.line(screen, color, (0, y), (width, y))


def draw_snake(
    screen: pygame.Surface,
    snake,
    cell: int,
) -> None:
    for i, pos in enumerate(snake.body):
        rect = pygame.Rect(
            pos.x * cell + 2,
            pos.y * cell + 2,
            cell - 4,
            cell - 4,
        )
        color = (0, 255, 100) if i == 0 else (0, 180, 70)
        pygame.draw.rect(screen, color, rect, border_radius=4)


def draw_food(
    screen: pygame.Surface,
    food,
    cell: int,
) -> None:
    if not food.position:
        return
    if food.type == "GoldenApple":
        color = (255, 215, 0)
    elif food.type == "Bonus":
        color = (150, 100, 255)
    else:
        color = (255, 60, 60)
    center = (
        food.position.x * cell + cell // 2,
        food.position.y * cell + cell // 2,
    )
    pygame.draw.circle(screen, color, center, cell // 2 - 4)


def draw_score(
    screen: pygame.Surface,
    score: int,
    font: pygame.font.Font,
) -> None:
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
