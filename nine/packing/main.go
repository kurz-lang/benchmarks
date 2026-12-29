// Packs 2 MB with LZ77: a part that was there before becomes its distance and length. Then unpacks it.
package main

import (
	"bytes"
	"fmt"
)

const SIZE = 2000000

var seed int64 = 11

func next(limit int64) int {
	seed = seed * 16807 % 2147483647
	return int(seed % limit)
}

func made() []byte {
	words := make([][]byte, 500)
	for i := range words {
		words[i] = make([]byte, 2+next(8))
		for j := range words[i] {
			words[i][j] = byte(97 + next(26))
		}
	}
	data := make([]byte, 0, SIZE+16)
	for len(data) < SIZE {
		data = append(data, words[next(500)]...)
		data = append(data, 32)
	}
	return data[:SIZE]
}

func placeOf(p []byte) uint32 {
	return (uint32(p[0]) | uint32(p[1])<<8 | uint32(p[2])<<16) * 506832829 >> 17
}

// A bit in front of each group of 8 parts tells whether it is a byte, or two bytes of distance and one of length.
func pack(data []byte) []byte {
	last := make([]int32, 32768) // the position + 1
	out := make([]byte, 0, len(data)/2)
	flags, parts, i := 0, 0, 0
	for i < len(data) {
		if parts%8 == 0 {
			flags = len(out)
			out = append(out, 0)
		}
		length, distance := 0, 0
		if i+3 <= len(data) {
			place := placeOf(data[i:])
			before := int(last[place]) - 1
			distance = i - before
			if before >= 0 && distance < 65536 {
				most := min(255, len(data)-i)
				for length < most && data[before+length] == data[i+length] {
					length++
				}
			}
			last[place] = int32(i + 1)
		}
		if length >= 4 {
			out[flags] |= 1 << (parts % 8)
			out = append(out, byte(distance), byte(distance>>8), byte(length))
			i += length
		} else {
			out = append(out, data[i])
			i++
		}
		parts++
	}
	return out
}

func unpack(packed []byte) []byte {
	out := make([]byte, 0, SIZE)
	for i := 0; i < len(packed); {
		flags := packed[i]
		i++
		for bit := 0; bit < 8 && i < len(packed); bit++ {
			if flags>>bit&1 == 1 {
				from := len(out) - (int(packed[i]) | int(packed[i+1])<<8)
				for j := from; j < from+int(packed[i+2]); j++ {
					out = append(out, out[j])
				}
				i += 3
			} else {
				out = append(out, packed[i])
				i++
			}
		}
	}
	return out
}

func main() {
	data := made()
	for round := 1; round <= 5; round++ {
		packed := pack(data)
		back := unpack(packed)
		if len(back) != SIZE {
			panic("wrong length")
		}
		if round == 5 {
			sum := 0
			for _, x := range packed {
				sum = (sum*31 + int(x)) % 1000000007
			}
			fmt.Println(len(data), "bytes became", len(packed), "check", sum, bytes.Equal(back, data))
		}
	}
}
