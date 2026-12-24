/* census.c -- orbit census of F(a,b) = (b, a + beta b + c b^2 + d b^3) mod p^k by exhaustive cycle walking.
   usage: census p k beta c [d]   prints "p k beta c d orbits" then "length count" lines */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    uint64_t p = strtoull(argv[1], 0, 10); int k = atoi(argv[2]);
    long long beta = atoll(argv[3]), c = atoll(argv[4]), d = argc > 5 ? atoll(argv[5]) : 0;
    uint64_t q = 1; for (int i = 0; i < k; i++) q *= p;
    uint64_t N = q * q, B = ((beta % (long long)q) + q) % q, C = ((c % (long long)q) + q) % q, D = ((d % (long long)q) + q) % q;
    uint8_t *seen = calloc((N + 7) / 8, 1); if (!seen) { fprintf(stderr, "alloc\n"); return 1; }
    uint64_t cap = 1 << 16, *keys = calloc(cap, 8), *vals = calloc(cap, 8), orbits = 0;
    for (uint64_t s = 0; s < N; s++) {
        if (seen[s >> 3] & (1 << (s & 7))) continue;
        uint64_t a = s / q, b = s % q, len = 0, x = s;
        while (!(seen[x >> 3] & (1 << (x & 7)))) {
            seen[x >> 3] |= 1 << (x & 7);
            u128 b2 = (u128)b * b % q;
            uint64_t nb = (uint64_t)(((u128)a + (u128)B * b + (u128)C * b2 + (u128)D * (b2 * b % q)) % q);
            a = b; b = nb; x = a * q + b; len++;
        }
        orbits++;
        uint64_t h = (len * 0x9E3779B97F4A7C15ULL) & (cap - 1);
        while (keys[h] && keys[h] != len) h = (h + 1) & (cap - 1);
        keys[h] = len; vals[h]++;
    }
    printf("%llu %d %lld %lld %lld %llu\n", (unsigned long long)p, k, beta, c, d, (unsigned long long)orbits);
    for (uint64_t h = 0; h < cap; h++) if (keys[h]) printf("%llu %llu\n", (unsigned long long)keys[h], (unsigned long long)vals[h]);
    return 0;
}
