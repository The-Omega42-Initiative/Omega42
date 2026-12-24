/* fixedL.c -- tree search for S_k(L) = { x mod p^k : F^L(x) = x mod p^k }, F(a,b) = (b, a + beta b + c b^2 + d b^3).
   Prints |S_k| and the number of points of exact period L at each depth.  usage: fixedL p L K beta c [d] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t B, C, D;
static inline void st(uint64_t *a, uint64_t *b, uint64_t q) {
    u128 b2 = (u128)*b * *b % q;
    uint64_t nb = (uint64_t)(((u128)*a + (u128)(B % q) * *b + (u128)(C % q) * b2 + (u128)(D % q) * (b2 * *b % q)) % q); *a = *b; *b = nb; }
int main(int argc, char **argv) {
    uint64_t p = strtoull(argv[1], 0, 10); int L = atoi(argv[2]), K = atoi(argv[3]);
    long long beta = atoll(argv[4]), c = atoll(argv[5]), d = argc > 6 ? atoll(argv[6]) : 0;
    uint64_t big = 1; for (int i = 0; i < K + 1; i++) big *= p;
    B = ((beta % (long long)big) + big) % big; C = ((c % (long long)big) + big) % big; D = ((d % (long long)big) + big) % big;
    uint64_t q = p, n = 0, *A = malloc(16 * p * p);
    for (uint64_t a = 0; a < p; a++) for (uint64_t b = 0; b < p; b++) {
        uint64_t x = a, y = b; for (int i = 0; i < L; i++) st(&x, &y, q);
        if (x == a && y == b) { A[2*n] = a; A[2*n+1] = b; n++; } }
    for (int k = 1; ; k++) {
        uint64_t exact = 0;
        for (uint64_t i = 0; i < n; i++) { uint64_t x = A[2*i], y = A[2*i+1]; int per;
            for (per = 1; per <= L; per++) { st(&x, &y, q); if (x == A[2*i] && y == A[2*i+1]) break; }
            if (per == L) exact++; }
        printf("k=%d |S_k|=%llu exact_period_points=%llu cycles=%llu\n", k, (unsigned long long)n, (unsigned long long)exact, (unsigned long long)(exact / L)); fflush(stdout);
        if (k == K) break;
        uint64_t q1 = q * p, m = 0;
        if (k + 1 == K) {   /* last level: count only */
            for (uint64_t i = 0; i < n; i++) for (uint64_t u = 0; u < p; u++) for (uint64_t v = 0; v < p; v++) {
                uint64_t a = A[2*i] + u * q, b = A[2*i+1] + v * q, x = a, y = b;
                for (int j = 0; j < L; j++) st(&x, &y, q1);
                if (x == a && y == b) m++; }
            printf("k=%d |S_k|=%llu (count only)\n", K, (unsigned long long)m); return 0; }
        uint64_t *Bv = malloc(16 * (n * p * p + 1));
        if (!Bv) { printf("memory\n"); return 1; }
        for (uint64_t i = 0; i < n; i++) for (uint64_t u = 0; u < p; u++) for (uint64_t v = 0; v < p; v++) {
            uint64_t a = A[2*i] + u * q, b = A[2*i+1] + v * q, x = a, y = b;
            for (int j = 0; j < L; j++) st(&x, &y, q1);
            if (x == a && y == b) { Bv[2*m] = a; Bv[2*m+1] = b; m++; } }
        free(A); A = Bv; n = m; q = q1;
        
    }
    return 0;
}
