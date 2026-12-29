// Breakout that plays itself: four balls, 160 bricks, and a paddle that follows the lowest ball.
const [WIDTH, HEIGHT, COLUMNS, ROWS] = [400, 300, 20, 8];

let seed = 21;
function next(limit) {
  seed = (seed * 16807) % 2147483647;
  return seed % limit;
}

const wall = () => Array.from({ length: ROWS }, (_, row) => new Array(COLUMNS).fill(2 - Math.floor(row / 4)));

let bricks = wall();
let left = ROWS * COLUMNS;
const balls = [0, 1, 2, 3].map((i) => ({ x: 100 + i * 50, y: 200, dx: i - 1.5, dy: -2 }));
let paddle = 200;
let score = 0;
let lost = 0;
let levels = 1;

function move(ball) {
  ball.x += ball.dx;
  ball.y += ball.dy;
  if (ball.x < 0 || ball.x >= WIDTH) {
    ball.dx = -ball.dx;
    ball.x += 2 * ball.dx;
  }
  if (ball.y < 0) {
    ball.dy = -ball.dy;
    ball.y += 2 * ball.dy;
  }
  if (ball.y >= 30 && ball.y < 110) {
    const row = Math.floor((ball.y - 30) / 10);
    const column = Math.floor(ball.x / 20);
    if (bricks[row][column] > 0) {
      bricks[row][column]--;
      ball.dy = -ball.dy;
      if (bricks[row][column] === 0) {
        left--;
        score += (ROWS - row) * 10;
      }
    }
  } else if (ball.y >= HEIGHT - 10) {
    if (Math.abs(ball.x - paddle) <= 30) {
      ball.dy = -Math.abs(ball.dy);
      ball.dx = (ball.x - paddle) / 10 + (next(100) - 50) / 100;
    } else {
      lost++;
      ball.x = 200;
      ball.y = 150;
      ball.dx = (next(600) - 300) / 100;
      ball.dy = -2;
    }
  }
}

for (let step = 0; step < 1500000; step++) {
  for (const ball of balls) move(ball);
  let lowest = balls[0];
  for (const ball of balls) if (ball.y > lowest.y) lowest = ball;
  paddle += Math.max(-3, Math.min(3, lowest.x - paddle));
  if (left === 0) {
    bricks = wall();
    left = ROWS * COLUMNS;
    levels++;
  }
}
console.log(`score ${score} lost ${lost} levels ${levels} left ${left} paddle ${paddle.toFixed(3)}`);
