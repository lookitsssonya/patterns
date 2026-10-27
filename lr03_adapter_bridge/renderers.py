from abc import ABC, abstractmethod

import pygame


class IRenderer(ABC):
    @abstractmethod
    def render(self, game):
        ...


class PygameRenderer(IRenderer):
    def __init__(self, screen, cell=40, food_images=None, textures=None):
        self.screen = screen
        self.cell = cell
        self.font = pygame.font.Font(None, 28)
        self.small = pygame.font.Font(None, 20)
        self.food_images = food_images or {}
        self.textures = textures

    def render(self, game):
        self._background()
        self._obstacles(game)
        self._snake(game)
        self._food(game)

    def render_field(self, game):
        self._background()
        self._obstacles(game)
        self._snake(game)
        self._food(game)

    def render_hud(self, game, field_rect):
        _, _, _, _ = field_rect

        top_h = 34
        panel = pygame.Surface(
            (self.screen.get_width(), top_h),
            pygame.SRCALPHA,
        )
        panel.fill((0, 0, 0, 160))
        self.screen.blit(panel, (0, 0))

        state_color = {
            "Running": (120, 230, 140),
            "Paused": (250, 210, 90),
            "GameOver": (255, 100, 100),
        }.get(game.state_name, (255, 255, 255))

        strat_color = {
            "Normal": (200, 200, 200),
            "Speed": (255, 160, 60),
            "Zigzag": (200, 140, 255),
            "Invincible": (80, 230, 230),
        }.get(game.strategy_name, (200, 200, 200))

        items = [
            (f"Счёт: {game.score_display.value}", (255, 255, 255)),
            (f"Рекорд: {game.high_score.best}", (255, 215, 0)),
            (f"Длина: {len(game.snake.body)}", (200, 200, 200)),
            (game.state_name, state_color),
            (f"Стратегия: {game.strategy_name}", strat_color),
        ]

        x = 12
        for text, color in items:
            surf = self.font.render(text, True, color)
            self.screen.blit(surf, (x, 8))
            x += surf.get_width() + 24

        bot_h = 48
        panel2 = pygame.Surface(
            (self.screen.get_width(), bot_h),
            pygame.SRCALPHA,
        )
        panel2.fill((0, 0, 0, 160))
        self.screen.blit(
            panel2,
            (0, self.screen.get_height() - bot_h),
        )

        line1 = self.small.render(
            "Движение: WASD / стрелки          "
            "Мышь: M (вкл/выкл)",
            True,
            (220, 220, 220),
        )
        line2 = self.small.render(
            "P пауза    Z undo    F5 save    F9 load    "
            "Tab стратегия    R рендер    Esc выход",
            True,
            (180, 180, 180),
        )

        self.screen.blit(
            line1,
            (12, self.screen.get_height() - bot_h + 6),
        )
        self.screen.blit(
            line2,
            (12, self.screen.get_height() - bot_h + 26),
        )

    def _background(self):
        if self.textures is None:
            self._grid()
            return
        grass = self.textures.get("grass")
        w, h = self.screen.get_size()
        for x in range(0, w, self.cell):
            for y in range(0, h, self.cell):
                self.screen.blit(grass.surface, (x, y))
        self._grid()

    def _grid(self):
        w, h = self.screen.get_size()
        for x in range(0, w + 1, self.cell):
            pygame.draw.line(
                self.screen, (40, 40, 50), (x, 0), (x, h)
            )
        for y in range(0, h + 1, self.cell):
            pygame.draw.line(
                self.screen, (40, 40, 50), (0, y), (w, y)
            )

    def _snake(self, game):
        for i, p in enumerate(game.snake.body):
            r = pygame.Rect(
                p.x * self.cell + 2,
                p.y * self.cell + 2,
                self.cell - 4,
                self.cell - 4,
            )
            color = (0, 255, 100) if i == 0 else (0, 180, 70)
            pygame.draw.rect(self.screen, color, r, border_radius=4)

    def _food(self, game):
        if not game.food.position:
            return
        img = self.food_images.get(game.food.type)
        if img is not None:
            img.draw(
                self.screen,
                game.food.position.x * self.cell,
                game.food.position.y * self.cell,
            )
        else:
            pygame.draw.circle(
                self.screen,
                (255, 60, 60),
                (
                    game.food.position.x * self.cell + self.cell // 2,
                    game.food.position.y * self.cell + self.cell // 2,
                ),
                self.cell // 2 - 4,
            )

    def _obstacles(self, game):
        for pos, color in game.field_tree.render_info():
            self._draw_brick(pos, color)

    def _draw_brick(self, pos, base_color):
        x = pos.x * self.cell
        y = pos.y * self.cell
        c = self.cell

        mortar = tuple(max(0, v - 40) for v in base_color)
        pygame.draw.rect(self.screen, mortar, (x, y, c, c))

        brick_h = c // 2
        gap = 2
        for row in range(2):
            row_y = y + row * brick_h
            offset = 0 if row == 0 else c // 2
            xs = [x + offset, x + offset + c // 2]
            for bx in xs:
                left = max(x, bx)
                right = min(x + c, bx + c // 2 - gap)
                if right <= left:
                    continue
                pygame.draw.rect(
                    self.screen,
                    base_color,
                    (left, row_y + gap // 2, right - left, brick_h - gap),
                )


class ConsoleRenderer(IRenderer):
    def render(self, game):
        print(
            f"[Console] score={game.score} "
            f"len={len(game.snake.body)} "
            f"head={game.snake.get_head()} "
            f"state={game.state_name}"
        )
