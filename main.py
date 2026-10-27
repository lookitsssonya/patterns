import os
import queue
import threading

import pygame

from core.direction import Direction
from core.field import Field
from core.food import Food
from core.position import Position
from core.snake import Snake

from lr01_singleton.game_config import GameConfig
from lr02_factory_prototype.factories import (
    EasyLevelFactory,
    HardLevelFactory,
    NormalLevelFactory,
)
from lr02_factory_prototype.food_prototype import FoodPrototypeRegistry
from lr03_adapter_bridge.game import Game
from lr03_adapter_bridge.input import KeyboardInput
from lr03_adapter_bridge.mouse_adapter import MouseAdapter, MouseSensor
from lr03_adapter_bridge.renderers import ConsoleRenderer, PygameRenderer
from lr04_composite_decorator.field_tree import CellElement, FieldTree
from lr05_facade_flyweight.game_facade import GameFacade
from lr05_facade_flyweight.texture_factory import TextureFactory
from lr06_proxy.food_image_proxy import make_food_proxy
from lr07_command_iterator.commands import (
    EatCommand,
    MoveCommand,
    TickCommand,
)
from lr07_command_iterator.invoker import CommandInvoker
from lr08_chain.collision_chain import (
    CollisionContext,
    FoodHandler,
    ObstacleHandler,
    SelfHandler,
    WallHandler,
)
from lr09_mediator_memento.game_mediator import GameMediator
from lr09_mediator_memento.memento import GameHistory, GameMemento
from lr10_observer_state.observers import HighScoreTracker, ScoreDisplay
from lr10_observer_state.states import (
    GameOverState,
    PausedState,
    RunningState,
)
from lr11_strategy_template.game_loop import GameLoop
from lr11_strategy_template.movements import (
    InvincibleMovement,
    NormalMovement,
    SpeedMovement,
    ZigzagMovement,
)
from lr13_api_gateway.gateway import ApiGateway
from lr13_api_gateway.services import (
    GameService,
    LeaderboardService,
    ScoreService,
)
from lr14_repository.repository import FileScoreRepository
from lr14_repository.score import Score
from lr15_producer_consumer.food_pipeline import (
    FoodConsumer,
    FoodProducer,
)

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")


class SnakeGame(Game, GameLoop):
    def __init__(self, renderer):
        Game.__init__(self, renderer)

        self.config = GameConfig()
        self.config.set_difficulty("Normal")
        self.field = Field(self.config.width, self.config.height)
        self.snake = Snake(
            Position(self.config.width // 2, self.config.height // 2)
        )
        self.food = Food(self.config.width, self.config.height)
        self.obstacles = []
        self.score = 0
        self._state = RunningState()
        self._running = True
        self._saved_memento = None

        self.field_tree = FieldTree()
        self._rebuild_tree()

        self.prototypes = FoodPrototypeRegistry()
        for kind, base in (
            ("Apple", 10),
            ("Bonus", 25),
            ("GoldenApple", 50),
        ):
            proto = Food(self.config.width, self.config.height)
            proto.type = kind
            proto.base_score = base
            self.prototypes.register(kind, proto)
        self._spawn_level("Normal")

        self.keyboard = KeyboardInput()
        self.mouse_sensor = MouseSensor()
        self.mouse_adapter = MouseAdapter(self.mouse_sensor)
        self.use_mouse = False
        self._console_renderer = ConsoleRenderer()

        self.textures = TextureFactory(ASSETS_DIR, size=40)
        for k in ("apple", "bonus", "golden", "grass"):
            self.textures.get(k)

        self.food_images = {
            "Apple": make_food_proxy(ASSETS_DIR, "apple", 40),
            "Bonus": make_food_proxy(ASSETS_DIR, "bonus", 40),
            "GoldenApple": make_food_proxy(ASSETS_DIR, "golden", 40),
        }

        self.facade = GameFacade(self)

        self.invoker = CommandInvoker()

        self.wall_h = WallHandler()
        self.obs_h = ObstacleHandler()
        self.self_h = SelfHandler()
        self.food_h = FoodHandler()
        self.wall_h.set_next(self.obs_h)
        self.obs_h.set_next(self.self_h)
        self.self_h.set_next(self.food_h)

        self.mediator = GameMediator()
        self.mediator.snake = self.snake
        self.mediator.food = self.food
        self.history = GameHistory()

        self.score_display = ScoreDisplay()
        self.high_score = HighScoreTracker()
        self.mediator.attach(self.score_display)
        self.mediator.attach(self.high_score)

        self._strategy_cycle = [
            NormalMovement(),
            SpeedMovement(),
            ZigzagMovement(),
            InvincibleMovement(self.config.width, self.config.height),
        ]
        self._strategy_idx = 0
        self.strategy = self._strategy_cycle[0]

        self.gateway = ApiGateway()
        self.gateway.register("/game", GameService())
        self.gateway.register("/score", ScoreService())
        self.gateway.register("/leaderboard", LeaderboardService())
        self.gateway.call("/game/start")

        self.repo = FileScoreRepository(
            os.path.join(os.path.dirname(__file__), "scores.txt")
        )

        self.food_q = queue.Queue(maxsize=4)
        self.producer = FoodProducer(self.food_q)
        self.consumer = FoodConsumer(self.food_q)
        threading.Thread(
            target=self.producer.produce,
            daemon=True,
        ).start()
        threading.Thread(
            target=self.consumer.consume,
            args=(lambda: self.snake.body,),
            daemon=True,
        ).start()

    def _spawn_level(self, kind):
        factory = {
            "Easy": EasyLevelFactory,
            "Normal": NormalLevelFactory,
            "Hard": HardLevelFactory,
        }.get(kind, NormalLevelFactory)()
        self.obstacles = []
        for _ in range(factory.create_obstacle_count()):
            self._place_obstacle(factory.create_obstacle())
        f = factory.create_food()
        cloned = self.prototypes.clone(
            f.get_type(),
            self.config.width,
            self.config.height,
        )
        self.food.position = cloned.position
        self.food.type = cloned.type
        self.food.base_score = cloned.base_score
        occupied = self.snake.body + [o.position for o in self.obstacles]
        self.food.spawn(occupied)
        self._rebuild_tree()

    def _place_obstacle(self, tpl):
        import random

        for _ in range(100):
            p = Position(
                random.randint(0, self.config.width - 1),
                random.randint(0, self.config.height - 1),
            )
            if p not in self.snake.body and not any(
                o.position == p for o in self.obstacles
            ):
                tpl.position = p
                self.obstacles.append(tpl)
                return

    def _rebuild_tree(self):
        self.field_tree.clear()
        for o in self.obstacles:
            self.field_tree.add(CellElement(o.position, o.get_color()))

    def memento_save(self) -> GameMemento:
        return GameMemento(
            self.snake.body,
            self.score,
            self.food.position,
            self.food.type,
            self.food.base_score,
        )

    def memento_load(self, m: GameMemento):
        self.snake.body = [Position(p.x, p.y) for p in m.body]
        self.score = m.score
        if m.food_pos:
            self.food.position = m.food_pos
        self.food.type = m.food_type
        self.food.base_score = m.food_base_score
        self.mediator.score = self.score
        self.mediator.notify()

    def on_init(self):
        pass

    def on_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._running = False
            elif event.type == pygame.MOUSEMOTION and self.use_mouse:
                self.mouse_sensor.update(*event.rel)
            elif event.type == pygame.KEYDOWN:
                self._handle_key(event.key)
        if self.use_mouse:
            d = self.mouse_adapter.get_direction()
            if d:
                self.keyboard.feed(d)
        d = self.keyboard.get_direction()
        if d:
            self._state.handle_input(self, d)

    def _handle_key(self, key):
        kmap = {
            pygame.K_w: Direction.UP,
            pygame.K_UP: Direction.UP,
            pygame.K_s: Direction.DOWN,
            pygame.K_DOWN: Direction.DOWN,
            pygame.K_a: Direction.LEFT,
            pygame.K_LEFT: Direction.LEFT,
            pygame.K_d: Direction.RIGHT,
            pygame.K_RIGHT: Direction.RIGHT,
        }
        if key in kmap:
            self.keyboard.feed(kmap[key])
        elif key == pygame.K_p:
            if isinstance(self._state, RunningState):
                self.facade.pause()
            else:
                self.facade.resume()
        elif key == pygame.K_z:
            self.invoker.undo()
            self.mediator.score = self.score
            self.mediator.notify()
        elif key == pygame.K_F5:
            self._saved_memento = self.facade.save()
        elif key == pygame.K_F9:
            if self._saved_memento:
                self.facade.load(self._saved_memento)
        elif key == pygame.K_m:
            self.use_mouse = not self.use_mouse
            self.mouse_sensor.reset()
        elif key == pygame.K_TAB:
            self._strategy_idx = (
                self._strategy_idx + 1
            ) % len(self._strategy_cycle)
            self.strategy = self._strategy_cycle[self._strategy_idx]
        elif key == pygame.K_r:
            self.set_renderer(
                self._console_renderer
                if isinstance(self._renderer, PygameRenderer)
                else PygameRenderer(
                    pygame.display.get_surface(),
                    food_images=self.food_images,
                    textures=self.textures,
                )
            )
        elif key == pygame.K_ESCAPE:
            self._running = False

    def on_update(self):
        self._state.update(self)

    def on_render(self):
        self.draw()

    def on_cleanup(self):
        self.producer.stop()
        self.consumer.stop()
        self.repo.add(Score("Player", self.score))

    def is_over(self):
        return not self._running

    def step(self):
        tick = TickCommand()
        tick.add(
            MoveCommand(
                self.snake,
                self.snake._pending,
                self.strategy,
            )
        )
        tick.execute()

        ctx = CollisionContext(
            self.snake.get_head(),
            self.snake.body,
            self.field,
            self.food,
            self.obstacles,
        )
        self.wall_h.handle(ctx)

        if ctx.ate_food:
            eat = EatCommand(self)
            eat.execute()
            tick.add(eat)
            self.gateway.call("/score/add", str(self.food.get_score()))
            self.gateway.call("/leaderboard/submit", str(self.score))
            self.mediator.score = self.score
            self.mediator.notify()
            try:
                f = self.food_q.get_nowait()
                self.food.position = f.position
                self.food.type = f.type
            except queue.Empty:
                pass

        self.invoker.register(tick)

        if ctx.game_over:
            self._state = GameOverState()
            self._running = False

    @property
    def state_name(self):
        return self._state.name

    @property
    def strategy_name(self):
        return self.strategy.name

    def draw(self):
        self._renderer.render(self)

    def start(self):
        self._state = RunningState()

    def pause(self):
        self._state = PausedState()

    def resume(self):
        self._state = RunningState()

    def reset_state(self):
        self.snake = Snake(
            Position(self.config.width // 2, self.config.height // 2)
        )
        self.mediator.snake = self.snake
        self.score = 0
        self._state = RunningState()
        self._running = True
        self._spawn_level("Normal")
        self.invoker = CommandInvoker()
        self.history = GameHistory()
        self.mediator.score = 0
        self.mediator.notify()


def main():
    pygame.init()
    cfg = GameConfig()

    info = pygame.display.Info()
    screen_w, screen_h = info.current_w, info.current_h

    HUD_TOP = 34
    HUD_BOT = 48
    avail_w = screen_w
    avail_h = screen_h - HUD_TOP - HUD_BOT

    cell = min(avail_w // cfg.width, avail_h // cfg.height)
    field_w = cfg.width * cell
    field_h = cfg.height * cell

    screen = pygame.display.set_mode(
        (screen_w, screen_h),
        pygame.FULLSCREEN,
    )
    pygame.display.set_caption("Snake — Patterns (вариант 10)")
    clock = pygame.time.Clock()

    placeholder = PygameRenderer(screen, cell=cell)
    game = SnakeGame(placeholder)

    real = PygameRenderer(
        screen,
        cell=cell,
        food_images=game.food_images,
        textures=game.textures,
    )
    game.set_renderer(real)

    offset_x = (screen_w - field_w) // 2
    offset_y = HUD_TOP + (avail_h - field_h) // 2

    def render_and_tick():
        screen.fill((10, 10, 15))

        field_surf = pygame.Surface((field_w, field_h))
        real.screen = field_surf
        real.render_field(game)

        screen.blit(field_surf, (offset_x, offset_y))

        real.screen = screen
        real.render_hud(
            game,
            (offset_x, offset_y, field_w, field_h),
        )

        pygame.display.flip()
        clock.tick(cfg.speed)

    game.on_render = render_and_tick

    game.run()
    pygame.quit()


if __name__ == "__main__":
    main()
