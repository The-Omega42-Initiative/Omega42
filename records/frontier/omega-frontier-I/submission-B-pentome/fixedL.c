/* fixedL.c -- tree search for S_k(L) = { x mod 3^k : Sigma_c^L(x) = x mod 3^k }, k = 1..K, lifting from level k to k+1.
   For each level prints |S_k| and the number of cycles of exact length L at that level (points of exact period L / L).
   usage: fixedL L K [c] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static inline void sig(uint64_t *a, uint64_t *b, uint64_t q, uint64_t c) {
    uint64_t nb = (uint64_t)(((u128)*a + *b + (u128)c * ((u128)*b * *b % q)) % q); *a = *b; *b = nb; }
int main(int argc, char **argv) {
    int L = atoi(argv[1]), K = atoi(argv[2]); uint64_t c = argc > 3 ? strtoull(argv[3], 0, 10) : 1;
    uint64_t q = 3, cap = 1 << 20, n = 0;
    uint64_t *A = malloc(cap * 16), *B;
    for (uint64_t a = 0; a < 3; a++) for (uint64_t b = 0; b < 3; b++) {
        uint64_t x = a, y = b; for (int i = 0; i < L; i++) sig(&x, &y, q, c % q);
        if (x == a && y == b) { A[2*n] = a; A[2*n+1] = b; n++; } }
    for (int k = 1; ; k++) {
        /* exact-period-L count at level k */
        uint64_t exact = 0;
        for (uint64_t i = 0; i < n; i++) { uint64_t x = A[2*i], y = A[2*i+1]; int p = 0;
            for (p = 1; p <= L; p++) { sig(&x, &y, q, c % q); if (x == A[2*i] && y == A[2*i+1]) break; }
            if (p == L) exact++; }
        printf("k=%d |S_k|=%llu cycles_of_length_%d=%llu\n", k, (unsigned long long)n, L, (unsigned long long)(exact / L)); fflush(stdout);
        if (k == K) break;
        uint64_t q1 = q * 3, m = 0, cap1 = n * 9 + 16; B = malloc(cap1 * 16);
        for (uint64_t i = 0; i < n; i++) for (uint64_t u = 0; u < 3; u++) for (uint64_t v = 0; v < 3; v++) {
            uint64_t a = A[2*i] + u * q, b = A[2*i+1] + v * q, x = a, y = b;
            for (int j = 0; j < L; j++) sig(&x, &y, q1, c % q1);
            if (x == a && y == b) { B[2*m] = a; B[2*m+1] = b; m++; } }
        free(A); A = B; n = m; q = q1;
    }
    return 0;
}
