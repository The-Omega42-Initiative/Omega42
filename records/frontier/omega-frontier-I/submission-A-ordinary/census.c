/* census.c -- orbit census of Sigma_c(a,b) = (b, a + b + c b^2) mod 3^k by exhaustive cycle walking.
   usage: census k [c]   prints: k c orbits, then "length count" lines */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    int k = atoi(argv[1]); long long c = argc > 2 ? atoll(argv[2]) : 1;
    uint64_t q = 1; for (int i = 0; i < k; i++) q *= 3;
    uint64_t N = q * q;
    uint8_t *seen = calloc((N + 7) / 8, 1);
    if (!seen) { fprintf(stderr, "alloc\n"); return 1; }
    /* histogram of lengths: store in a simple open-addressing table */
    uint64_t cap = 1 << 16; uint64_t *keys = calloc(cap, 8), *vals = calloc(cap, 8);
    uint64_t orbits = 0; c = ((c % (long long)q) + q) % q;
    for (uint64_t s = 0; s < N; s++) {
        if (seen[s >> 3] & (1 << (s & 7))) continue;
        uint64_t a = s / q, b = s % q, len = 0, x = s;
        while (!(seen[x >> 3] & (1 << (x & 7)))) {
            seen[x >> 3] |= 1 << (x & 7);
            uint64_t nb = (a + b + (uint64_t)((__uint128_t)c * b % q * b % q)) % q;
            a = b; b = nb; x = a * q + b; len++;
        }
        orbits++;
        uint64_t h = (len * 0x9E3779B97F4A7C15ULL) & (cap - 1);
        while (keys[h] && keys[h] != len) h = (h + 1) & (cap - 1);
        keys[h] = len; vals[h]++;
    }
    printf("k=%d c=%lld orbits=%llu\n", k, c, (unsigned long long)orbits);
    for (uint64_t h = 0; h < cap; h++) if (keys[h]) printf("%llu %llu\n", (unsigned long long)keys[h], (unsigned long long)vals[h]);
    return 0;
}
