from core.draw_helpers import draw_grid, draw_snake, draw_food, draw_score


class View:
    def __init__(self, model, screen, cell=40):
        import pygame
        self.model = model
        self.screen = screen
        self.cell = cell
        self.font = pygame.font.Font(None, 28)

    def render(self):
        self.screen.fill((20, 20, 30))
        draw_grid(self.screen, self.cell)
        draw_snake(self.screen, self.model.snake, self.cell)
        draw_food(self.screen, self.model.food, self.cell)
        draw_score(self.screen, self.model.score, self.font)
