// Breakout that plays itself: four balls, 160 bricks, and a paddle that follows the lowest ball.
package main

import (
	"fmt"
	"math"
)

const WIDTH, HEIGHT, COLUMNS, ROWS = 400, 300, 20, 8

type Ball struct{ x, y, dx, dy float64 }

var seed int64 = 21

func next(limit int64) float64 {
	seed = seed * 16807 % 2147483647
	return float64(seed % limit)
}

var bricks [ROWS][COLUMNS]int
var left, score, lost, levels int
var paddle = 200.0

func newLevel() {
	for row := range bricks {
		for column := range bricks[row] {
			bricks[row][column] = 2 - row/4
		}
	}
	left = ROWS * COLUMNS
	levels++
}

func (ball *Ball) move() {
	ball.x += ball.dx
	ball.y += ball.dy
	if ball.x < 0 || ball.x >= WIDTH {
		ball.dx = -ball.dx
		ball.x += 2 * ball.dx
	}
	if ball.y < 0 {
		ball.dy = -ball.dy
		ball.y += 2 * ball.dy
	}
	if ball.y >= 30 && ball.y < 110 {
		row := int(ball.y-30) / 10
		brick := &bricks[row][int(ball.x)/20]
		if *brick > 0 {
			*brick--
			ball.dy = -ball.dy
			if *brick == 0 {
				left--
				score += (ROWS - row) * 10
			}
		}
	} else if ball.y >= HEIGHT-10 {
		if math.Abs(ball.x-paddle) <= 30 {
			ball.dy = -math.Abs(ball.dy)
			ball.dx = (ball.x-paddle)/10 + (next(100)-50)/100
		} else {
			lost++
			*ball = Ball{200, 150, (next(600) - 300) / 100, -2}
		}
	}
}

func main() {
	balls := make([]Ball, 4)
	for i := range balls {
		balls[i] = Ball{100 + float64(i)*50, 200, float64(i) - 1.5, -2}
	}
	newLevel()
	for step := 0; step < 1500000; step++ {
		for i := range balls {
			balls[i].move()
		}
		lowest := &balls[0]
		for i := range balls {
			if balls[i].y > lowest.y {
				lowest = &balls[i]
			}
		}
		paddle += max(-3, min(3, lowest.x-paddle))
		if left == 0 {
			newLevel()
		}
	}
	fmt.Printf("score %d lost %d levels %d left %d paddle %.3f\n", score, lost, levels, left, paddle)
}
