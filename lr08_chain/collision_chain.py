from abc import ABC


class CollisionContext:
    def __init__(self, head, body, field, food, obstacles):
        self.head = head
        self.body = body
        self.field = field
        self.food = food
        self.obstacles = obstacles
        self.game_over = False
        self.ate_food = False


class CollisionHandler(ABC):
    def __init__(self):
        self._next = None

    def set_next(self, h):
        self._next = h
        return h

    def handle(self, ctx):
        if self._next:
            self._next.handle(ctx)


class WallHandler(CollisionHandler):
    def handle(self, ctx):
        if not ctx.field.is_inside(ctx.head):
            ctx.game_over = True
            return
        super().handle(ctx)


class ObstacleHandler(CollisionHandler):
    def handle(self, ctx):
        for o in ctx.obstacles:
            if o.position == ctx.head:
                ctx.game_over = True
                return
        super().handle(ctx)


class SelfHandler(CollisionHandler):
    def handle(self, ctx):
        if ctx.head in ctx.body[1:]:
            ctx.game_over = True
            return
        super().handle(ctx)


class FoodHandler(CollisionHandler):
    def handle(self, ctx):
        if ctx.head == ctx.food.position:
            ctx.ate_food = True
        super().handle(ctx)
