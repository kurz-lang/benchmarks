// Multiplies two matrices of 400 x 400 small decimals.
const N: usize = 400;

fn made(factor: usize) -> Vec<f32> {
    (0..N * N).map(|i| ((i / N * factor + i % N * 7) % 10) as f32 / 4.0).collect()
}

fn times(a: &[f32], b: &[f32]) -> Vec<f32> {
    let mut result = vec![0.0; N * N];
    for (line, row) in result.chunks_mut(N).zip(a.chunks(N)) {
        for (x, other) in row.iter().zip(b.chunks(N)) {
            for (place, y) in line.iter_mut().zip(other) {
                *place += x * y;
            }
        }
    }
    result
}

fn main() {
    let (a, b) = (made(3), made(5));
    let c = times(&times(&a, &b), &b);
    println!("{:.1} {:.1} {:.1}", c[0], c[17 * N + 331], c[N * N - 1]);
    println!("sum {:.1}", c.iter().map(|&x| x as f64).sum::<f64>());
}
