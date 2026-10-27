from core.field import Field
from core.food import Food
from core.position import Position
from core.snake import Snake


class Model:
    def __init__(self, width=20, height=20):
        self.field = Field(width, height)
        self.snake = Snake(Position(width // 2, height // 2))
        self.food = Food(width, height)
        self.food.spawn(self.snake.body)
        self.score = 0
        self.game_over = False
        self.paused = False

    def update(self):
        if self.paused or self.game_over:
            return
        self.snake.move()
        head = self.snake.get_head()
        if not self.field.is_inside(head) or self.snake.check_self_collision():
            self.game_over = True
            return
        if head == self.food.position:
            self.score += self.food.get_score()
            self.snake.grow()
            self.food.spawn(self.snake.body)
