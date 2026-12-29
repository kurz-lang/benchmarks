// Words with the same letters belong together.
package main

import (
	"cmp"
	"fmt"
	"slices"
	"strings"
)

var seed = 7

func next(limit int) int {
	seed = seed * 16807 % 2147483647
	return seed % limit
}

func word() string {
	letters := make([]byte, 3+next(4))
	for i := range letters {
		letters[i] = "aeinorst"[next(8)]
	}
	return string(letters)
}

func main() {
	seen := map[string]bool{}
	groups := map[string][]string{}
	for i := 0; i < 200000; i++ {
		each := word()
		if seen[each] {
			continue
		}
		seen[each] = true
		letters := []byte(each)
		slices.Sort(letters)
		groups[string(letters)] = append(groups[string(letters)], each)
	}
	found := []string{}
	for key, members := range groups {
		if len(members) > 1 {
			found = append(found, key)
		}
	}
	fmt.Println(len(seen), "words,", len(groups), "groups,", len(found), "with more than one word")
	slices.SortFunc(found, func(a, b string) int {
		return cmp.Or(len(groups[b])-len(groups[a]), strings.Compare(a, b))
	})
	for _, key := range found[:10] {
		members := groups[key]
		slices.Sort(members)
		fmt.Println(key, len(members), strings.Join(members[:min(4, len(members))], " "))
	}
}
