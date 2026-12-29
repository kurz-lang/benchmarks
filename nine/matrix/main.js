// Multiplies two matrices of 400 x 400 small decimals.
const N = 400;

function made(factor) {
  return Float32Array.from({ length: N * N }, (_, i) => ((Math.floor(i / N) * factor + (i % N) * 7) % 10) / 4);
}

function times(a, b) {
  const result = new Float32Array(N * N);
  for (let i = 0; i < N; i++) {
    for (let k = 0; k < N; k++) {
      const x = a[i * N + k];
      for (let j = 0; j < N; j++) result[i * N + j] += x * b[k * N + j];
    }
  }
  return result;
}

const a = made(3);
const b = made(5);
const c = times(times(a, b), b);
console.log(`${c[0].toFixed(1)} ${c[17 * N + 331].toFixed(1)} ${c[N * N - 1].toFixed(1)}`);
console.log(`sum ${c.reduce((sum, x) => sum + x, 0).toFixed(1)}`);
