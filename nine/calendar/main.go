// Merges the meetings of each person, and finds times when a whole group is free.
package main

import (
	"cmp"
	"fmt"
	"slices"
)

const DAYS = 60

type Time struct{ start, end int }

var seed = 99

func next(limit int) int {
	seed = seed * 16807 % 2147483647
	return seed % limit
}

func merged(times []Time) []Time {
	slices.SortFunc(times, func(a, b Time) int { return cmp.Or(a.start-b.start, a.end-b.end) })
	result := []Time{}
	for _, time := range times {
		if last := len(result) - 1; last >= 0 && time.start <= result[last].end {
			result[last].end = max(result[last].end, time.end)
		} else {
			result = append(result, time)
		}
	}
	return result
}

func clock(minute int) string { return fmt.Sprintf("%02d:%02d", minute/60, minute%60) }

func main() {
	people := make([][]Time, 3000)
	total := 0
	for i := range people {
		times := make([]Time, 200)
		for j := range times {
			start := next(DAYS * 1440)
			times[j] = Time{start, start + 15 + next(6)*15}
		}
		people[i] = merged(times)
		for _, time := range people[i] {
			total += time.end - time.start
		}
	}
	fmt.Println("busy minutes", total)

	slots, minutes := 0, 0
	for first := 0; first < len(people); first += 5 {
		busy := merged(slices.Concat(people[first : first+5]...))
		i := 0
		for day := 0; day < DAYS; day++ {
			freeFrom, closing := day*1440+540, day*1440+1020
			for i < len(busy) && busy[i].end <= freeFrom {
				i++
			}
			for freeFrom < closing {
				until := closing
				if i < len(busy) {
					until = min(busy[i].start, closing)
				}
				if until-freeFrom >= 30 {
					slots++
					minutes += until - freeFrom
					if first == 0 && day < 4 {
						fmt.Printf("day %d: %s-%s\n", day+1, clock(freeFrom%1440), clock(until%1440))
					}
				}
				if i == len(busy) || busy[i].start >= closing {
					break
				}
				freeFrom = max(freeFrom, busy[i].end)
				i++
			}
			// the last meeting can go on until the next day
			if i > 0 {
				i--
			}
		}
	}
	fmt.Println("free", slots, "times,", minutes, "minutes")
}
