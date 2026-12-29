// A walk through a maze in 3D: 300 pictures of 320 x 200, drawn into memory.
package main

import (
	"fmt"
	"math"
)

const WIDTH, HEIGHT, SIZE = 320, 200, 16

var seed int64 = 3

func next(limit int64) int64 {
	seed = seed * 16807 % 2147483647
	return seed % limit
}

var textures [4][4096]uint32
var maze [SIZE * SIZE]uint8
var screen [WIDTH * HEIGHT]uint32
var x, y, dx, dy = 8.5, 8.5, 1.0, 0.0

func inverse(r float64) float64 {
	if r == 0 {
		return 1e30
	}
	return math.Abs(1 / r)
}

func draw(column int) {
	side := 1.32 * (float64(column) - WIDTH/2) / WIDTH
	rx, ry := dx-dy*side, dy+dx*side
	stepX, stepY := inverse(rx), inverse(ry)
	mapX, mapY := int(x), int(y)
	toX, wayX := (float64(mapX)+1-x)*stepX, 1
	if rx < 0 {
		toX, wayX = (x-float64(mapX))*stepX, -1
	}
	toY, wayY := (float64(mapY)+1-y)*stepY, 1
	if ry < 0 {
		toY, wayY = (y-float64(mapY))*stepY, -1
	}
	far, dark, kind := 0.0, false, uint8(0)
	for kind == 0 {
		dark = toY < toX
		if dark {
			far = toY
			toY += stepY
			mapY += wayY
		} else {
			far = toX
			toX += stepX
			mapX += wayX
		}
		kind = maze[mapY*SIZE+mapX]
	}
	place := y + far*ry
	if dark {
		place = x + far*rx
	}
	texture := &textures[kind-1]
	textureX := int((place - math.Floor(place)) * 64)
	height := int(HEIGHT/max(far, 0.01)) / 2 * 2
	top := max(0, (HEIGHT-height)/2)
	bottom := min(HEIGHT, (HEIGHT+height)/2)
	for row := 0; row < top; row++ {
		screen[row*WIDTH+column] = 0x303840
	}
	for row := top; row < bottom; row++ {
		color := texture[(2*row-HEIGHT+height)*64/(2*height)*64+textureX]
		if dark {
			color = color >> 1 & 0x7F7F7F
		}
		screen[row*WIDTH+column] = color
	}
	for row := bottom; row < HEIGHT; row++ {
		screen[row*WIDTH+column] = 0x605040
	}
}

func main() {
	for kind := range textures {
		for i := range textures[kind] {
			textures[kind][i] = uint32((i%64^i/64)*4*(0x010000>>(kind*8)|0x000100) | kind*24)
		}
	}
	for i := range maze {
		column, row := i%SIZE, i/SIZE
		if column == 0 || column == SIZE-1 || row == 0 || row == SIZE-1 {
			maze[i] = 1
		} else if next(100) < 20 {
			maze[i] = uint8(1 + next(4))
		}
	}
	for row := 7; row < 10; row++ {
		for column := 7; column < 10; column++ {
			maze[row*SIZE+column] = 0
		}
	}
	sum := 0
	for picture := 0; picture < 300; picture++ {
		for column := 0; column < WIDTH; column++ {
			draw(column)
		}
		for i := 0; i < len(screen); i += 97 {
			sum = (sum*31 + int(screen[i])) % 1000000007
		}
		turn := 0.1
		if maze[int(y+dy*0.3)*SIZE+int(x+dx*0.3)] == 0 {
			x += dx * 0.05
			y += dy * 0.05
			turn = 0.02
		}
		turnedX, turnedY := dx-dy*turn, dy+dx*turn
		length := math.Sqrt(turnedX*turnedX + turnedY*turnedY)
		dx, dy = turnedX/length, turnedY/length
	}
	fmt.Printf("at %.4f %.4f check %d\n", x, y, sum)
}
