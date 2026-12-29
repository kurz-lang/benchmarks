// Breakout that plays itself: four balls, 160 bricks, and a paddle that follows the lowest ball.
const WIDTH: f64 = 400.0;
const HEIGHT: f64 = 300.0;
const COLUMNS: usize = 20;
const ROWS: usize = 8;

struct Ball {
    x: f64,
    y: f64,
    dx: f64,
    dy: f64,
}

struct Game {
    seed: i64,
    bricks: [[i32; COLUMNS]; ROWS],
    left: usize,
    paddle: f64,
    score: usize,
    lost: i32,
    levels: i32,
}

impl Game {
    fn next(&mut self, limit: i64) -> f64 {
        self.seed = self.seed * 16807 % 2147483647;
        (self.seed % limit) as f64
    }

    fn new_level(&mut self) {
        for (row, bricks) in self.bricks.iter_mut().enumerate() {
            *bricks = [2 - row as i32 / 4; COLUMNS];
        }
        self.left = ROWS * COLUMNS;
        self.levels += 1;
    }

    fn move_ball(&mut self, ball: &mut Ball) {
        ball.x += ball.dx;
        ball.y += ball.dy;
        if ball.x < 0.0 || ball.x >= WIDTH {
            ball.dx = -ball.dx;
            ball.x += 2.0 * ball.dx;
        }
        if ball.y < 0.0 {
            ball.dy = -ball.dy;
            ball.y += 2.0 * ball.dy;
        }
        if (30.0..110.0).contains(&ball.y) {
            let row = (ball.y - 30.0) as usize / 10;
            let brick = &mut self.bricks[row][ball.x as usize / 20];
            if *brick > 0 {
                *brick -= 1;
                ball.dy = -ball.dy;
                if *brick == 0 {
                    self.left -= 1;
                    self.score += (ROWS - row) * 10;
                }
            }
        } else if ball.y >= HEIGHT - 10.0 {
            if (ball.x - self.paddle).abs() <= 30.0 {
                ball.dy = -ball.dy.abs();
                ball.dx = (ball.x - self.paddle) / 10.0 + (self.next(100) - 50.0) / 100.0;
            } else {
                self.lost += 1;
                *ball = Ball { x: 200.0, y: 150.0, dx: (self.next(600) - 300.0) / 100.0, dy: -2.0 };
            }
        }
    }
}

fn main() {
    let mut balls: Vec<Ball> =
        (0..4).map(|i| Ball { x: 100.0 + i as f64 * 50.0, y: 200.0, dx: i as f64 - 1.5, dy: -2.0 }).collect();
    let mut game =
        Game { seed: 21, bricks: [[0; COLUMNS]; ROWS], left: 0, paddle: 200.0, score: 0, lost: 0, levels: 0 };
    game.new_level();
    for _ in 0..1500000 {
        for ball in &mut balls {
            game.move_ball(ball);
        }
        let mut lowest = &balls[0];
        for ball in &balls {
            if ball.y > lowest.y {
                lowest = ball;
            }
        }
        game.paddle += (lowest.x - game.paddle).clamp(-3.0, 3.0);
        if game.left == 0 {
            game.new_level();
        }
    }
    println!(
        "score {} lost {} levels {} left {} paddle {:.3}",
        game.score, game.lost, game.levels, game.left, game.paddle
    );
}
