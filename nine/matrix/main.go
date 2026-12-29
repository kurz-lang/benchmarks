// Multiplies two matrices of 400 x 400 small decimals.
package main

import "fmt"

const N = 400

func made(factor int) []float32 {
	m := make([]float32, N*N)
	for i := range m {
		m[i] = float32((i/N*factor+i%N*7)%10) / 4
	}
	return m
}

func times(a, b []float32) []float32 {
	result := make([]float32, N*N)
	for i := 0; i < N; i++ {
		line := result[i*N : (i+1)*N]
		for k := 0; k < N; k++ {
			x := a[i*N+k]
			other := b[k*N : (k+1)*N]
			for j, y := range other {
				line[j] += x * y
			}
		}
	}
	return result
}

func main() {
	a, b := made(3), made(5)
	c := times(times(a, b), b)
	fmt.Printf("%.1f %.1f %.1f\n", c[0], c[17*N+331], c[N*N-1])
	sum := 0.0
	for _, x := range c {
		sum += float64(x)
	}
	fmt.Printf("sum %.1f\n", sum)
}
