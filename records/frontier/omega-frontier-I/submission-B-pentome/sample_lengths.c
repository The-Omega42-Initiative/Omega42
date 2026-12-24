/* sample_lengths.c -- fresh observations beyond exhaustive reach: the exact orbit length of uniformly drawn states
   of Sigma_c at depth k (walk until return).  usage: sample_lengths k n seed [c]   prints one length per line */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t s64;
static uint64_t rnd(void) { s64 ^= s64 << 13; s64 ^= s64 >> 7; s64 ^= s64 << 17; return s64; }
int main(int argc, char **argv) {
    int k = atoi(argv[1]); long n = atol(argv[2]); s64 = strtoull(argv[3], 0, 10) | 1; uint64_t c = argc > 4 ? strtoull(argv[4], 0, 10) : 1;
    uint64_t q = 1; for (int i = 0; i < k; i++) q *= 3;
    for (long i = 0; i < n; i++) {
        uint64_t a0 = rnd() % q, b0 = rnd() % q, a = a0, b = b0, len = 0;
        do { uint64_t nb = (uint64_t)(((u128)a + b + (u128)c * ((u128)b * b % q)) % q); a = b; b = nb; len++; } while (a != a0 || b != b0);
        printf("%llu\n", (unsigned long long)len);
    }
    return 0;
}
