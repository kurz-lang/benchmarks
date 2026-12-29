# Breakout that plays itself: four balls, 160 bricks, and a paddle that follows the lowest ball.
WIDTH, HEIGHT, COLUMNS, ROWS = 400, 300, 20, 8


class Ball:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy


class Game:
    def __init__(self):
        self.seed = 21
        self.balls = [Ball(100.0 + i * 50, 200.0, i - 1.5, -2.0) for i in range(4)]
        self.paddle = 200.0
        self.score = self.lost = self.levels = 0
        self.new_level()

    def new_level(self):
        self.bricks = [[2 - row // 4] * COLUMNS for row in range(ROWS)]
        self.left = ROWS * COLUMNS
        self.levels += 1

    def next(self, limit):
        self.seed = self.seed * 16807 % 2147483647
        return self.seed % limit

    def move(self, ball):
        ball.x += ball.dx
        ball.y += ball.dy
        if ball.x < 0 or ball.x >= WIDTH:
            ball.dx = -ball.dx
            ball.x += 2 * ball.dx
        if ball.y < 0:
            ball.dy = -ball.dy
            ball.y += 2 * ball.dy
        if 30 <= ball.y < 110:
            row = int(ball.y - 30) // 10
            column = int(ball.x) // 20
            if self.bricks[row][column] > 0:
                self.bricks[row][column] -= 1
                ball.dy = -ball.dy
                if self.bricks[row][column] == 0:
                    self.left -= 1
                    self.score += (ROWS - row) * 10
        elif ball.y >= HEIGHT - 10:
            if abs(ball.x - self.paddle) <= 30:
                ball.dy = -abs(ball.dy)
                ball.dx = (ball.x - self.paddle) / 10 + (self.next(100) - 50) / 100
            else:
                self.lost += 1
                ball.x = 200.0
                ball.y = 150.0
                ball.dx = (self.next(600) - 300) / 100
                ball.dy = -2.0

    def step(self):
        for ball in self.balls:
            self.move(ball)
        lowest = max(self.balls, key=lambda ball: ball.y)
        self.paddle += max(-3.0, min(3.0, lowest.x - self.paddle))
        if self.left == 0:
            self.new_level()


game = Game()
for _ in range(1500000):
    game.step()
print(f"score {game.score} lost {game.lost} levels {game.levels} left {game.left} paddle {game.paddle:.3f}")
