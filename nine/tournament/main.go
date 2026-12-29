// A chess tournament by the Swiss system: players with equal points meet, and nobody meets the same player twice.
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type Player struct {
	id, rating, points, strength int
	met                          []int
}

var seed = 42

func next(limit int) int {
	seed = seed * 16807 % 2147483647
	return seed % limit
}

func play(a, b *Player) {
	chance := (a.rating - b.rating + 2000) / 4
	result := next(1000)
	if result < chance-100 {
		a.points += 2
	} else if result < chance+100 {
		a.points++
		b.points++
	} else {
		b.points += 2
	}
	a.met = append(a.met, b.id)
	b.met = append(b.met, a.id)
}

func main() {
	players := make([]*Player, 3000)
	for i := range players {
		players[i] = &Player{id: i, rating: 1000 + next(1500)}
	}
	order := slices.Clone(players)
	for round := 0; round < 40; round++ {
		slices.SortFunc(order, func(a, b *Player) int {
			return cmp.Or(b.points-a.points, b.rating-a.rating, a.id-b.id)
		})
		paired := make([]bool, len(order))
		for i, a := range order {
			if paired[i] {
				continue
			}
			j := i + 1
			for j < len(order) && (paired[j] || slices.Contains(a.met, order[j].id)) {
				j++
			}
			if j == len(order) {
				a.points += 2
			} else {
				paired[j] = true
				play(a, order[j])
			}
		}
	}
	for _, player := range players {
		for _, i := range player.met {
			player.strength += players[i].points
		}
	}
	slices.SortFunc(order, func(a, b *Player) int {
		return cmp.Or(b.points-a.points, b.strength-a.strength, a.id-b.id)
	})
	sum := 0
	for i, p := range order {
		if i < 8 {
			fmt.Printf("%2d. player %4d  rating %d  points %.1f  strength %.1f\n", i+1, p.id, p.rating, float64(p.points)/2, float64(p.strength)/2)
		}
		sum += (i + 1) * p.id
	}
	fmt.Println("check", sum%1000003)
}
