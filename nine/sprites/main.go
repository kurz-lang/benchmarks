// 250 half transparent balls of 32 x 32 fly over a picture of 320 x 240, for 80 pictures.
package main

import "fmt"

const WIDTH, HEIGHT, SIZE = 320, 240, 32

type Sprite struct{ x, y, dx, dy, look int }

var seed int64 = 77

func next(limit int64) int {
	seed = seed * 16807 % 2147483647
	return int(seed % limit)
}

var looks [6][SIZE * SIZE]uint32
var screen [WIDTH * HEIGHT]uint32

func draw(sprite *Sprite) {
	left, top := sprite.x-16, sprite.y-16
	first, last := max(0, -left), min(SIZE, WIDTH-left)
	for row := max(0, -top); row < min(SIZE, HEIGHT-top); row++ {
		colors := looks[sprite.look][row*SIZE+first : row*SIZE+last]
		start := (top+row)*WIDTH + left + first
		line := screen[start : start+len(colors)]
		for i, color := range colors {
			solid := color >> 24
			if solid > 0 {
				old := line[i]
				redBlue := ((color&0xFF00FF)*solid + (old&0xFF00FF)*(256-solid)) >> 8 & 0xFF00FF
				green := ((color&0x00FF00)*solid + (old&0x00FF00)*(256-solid)) >> 8 & 0x00FF00
				line[i] = redBlue | green
			}
		}
	}
}

func main() {
	// Each point holds how solid it is (0 to 255) in front of its color
	for look := range looks {
		color := uint32(next(0x1000000))
		for i := range looks[look] {
			x, y := i%SIZE-16, i/SIZE-16
			if far := x*x + y*y; far < 256 {
				looks[look][i] = uint32(255-far*3/4)<<24 | color
			}
		}
	}
	sprites := make([]Sprite, 250)
	for i := range sprites {
		sprites[i] = Sprite{next(WIDTH), next(HEIGHT), next(7) - 3, next(7) - 3, next(6)}
	}
	sum := 0
	for picture := 0; picture < 80; picture++ {
		for i := range screen {
			screen[i] = uint32(i / WIDTH / 2 * 0x000101)
		}
		for i := range sprites {
			sprite := &sprites[i]
			draw(sprite)
			sprite.x += sprite.dx
			sprite.y += sprite.dy
			if sprite.x < 0 || sprite.x >= WIDTH {
				sprite.dx = -sprite.dx
			}
			if sprite.y < 0 || sprite.y >= HEIGHT {
				sprite.dy = -sprite.dy
			}
		}
		for i := 0; i < len(screen); i += 97 {
			sum = (sum*31 + int(screen[i])) % 1000000007
		}
	}
	fmt.Println("check", sum)
}
