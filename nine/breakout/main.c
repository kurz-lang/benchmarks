// Breakout that plays itself: four balls, 160 bricks, and a paddle that follows the lowest ball.
#include <math.h>
#include <stdint.h>
#include <stdio.h>

enum { WIDTH = 400, HEIGHT = 300, COLUMNS = 20, ROWS = 8, BALLS = 4 };

typedef struct { double x, y, dx, dy; } Ball;

static int64_t seed = 21;
static int next(int limit) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % limit);
}

static int bricks[ROWS][COLUMNS], left, levels, lost;
static int64_t score;
static double paddle = 200;

static void new_level(void) {
    for (int row = 0; row < ROWS; row++) {
        for (int column = 0; column < COLUMNS; column++) bricks[row][column] = 2 - row / 4;
    }
    left = ROWS * COLUMNS;
    levels++;
}

static void move(Ball *ball) {
    ball->x += ball->dx;
    ball->y += ball->dy;
    if (ball->x < 0 || ball->x >= WIDTH) {
        ball->dx = -ball->dx;
        ball->x += 2 * ball->dx;
    }
    if (ball->y < 0) {
        ball->dy = -ball->dy;
        ball->y += 2 * ball->dy;
    }
    if (ball->y >= 30 && ball->y < 110) {
        int row = (int)(ball->y - 30) / 10, column = (int)ball->x / 20;
        if (bricks[row][column] > 0) {
            ball->dy = -ball->dy;
            if (--bricks[row][column] == 0) {
                left--;
                score += (ROWS - row) * 10;
            }
        }
    } else if (ball->y >= HEIGHT - 10) {
        if (fabs(ball->x - paddle) <= 30) {
            ball->dy = -fabs(ball->dy);
            ball->dx = (ball->x - paddle) / 10 + (next(100) - 50) / 100.0;
        } else {
            lost++;
            *ball = (Ball){200, 150, (next(600) - 300) / 100.0, -2};
        }
    }
}

int main(void) {
    Ball balls[BALLS];
    for (int i = 0; i < BALLS; i++) balls[i] = (Ball){100 + i * 50, 200, i - 1.5, -2};
    new_level();
    for (int step = 0; step < 1500000; step++) {
        for (int i = 0; i < BALLS; i++) move(&balls[i]);
        const Ball *lowest = &balls[0];
        for (int i = 1; i < BALLS; i++) {
            if (balls[i].y > lowest->y) lowest = &balls[i];
        }
        paddle += fmax(-3, fmin(3, lowest->x - paddle));
        if (left == 0) new_level();
    }
    printf("score %lld lost %d levels %d left %d paddle %.3f\n", (long long)score, lost, levels, left, paddle);
}
