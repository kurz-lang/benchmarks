// Multiplies two matrices of 400 x 400 small decimals.
#include <stdio.h>
#include <stdlib.h>

enum { N = 400 };

static float *made(int factor) {
    float *m = malloc(N * N * sizeof *m);
    for (int i = 0; i < N * N; i++) m[i] = (float)((i / N * factor + i % N * 7) % 10) / 4;
    return m;
}

static float *times(const float *a, const float *b) {
    float *result = calloc(N * N, sizeof *result);
    for (int i = 0; i < N; i++) {
        float *restrict line = result + i * N;
        for (int k = 0; k < N; k++) {
            float x = a[i * N + k];
            const float *other = b + k * N;
            for (int j = 0; j < N; j++) line[j] += x * other[j];
        }
    }
    return result;
}

int main(void) {
    float *a = made(3), *b = made(5);
    float *ab = times(a, b), *c = times(ab, b);
    printf("%.1f %.1f %.1f\n", c[0], c[17 * N + 331], c[N * N - 1]);
    double sum = 0;
    for (int i = 0; i < N * N; i++) sum += c[i];
    printf("sum %.1f\n", sum);
    free(a);
    free(b);
    free(ab);
    free(c);
}
