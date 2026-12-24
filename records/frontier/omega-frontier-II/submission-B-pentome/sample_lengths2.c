/* sample_lengths2.c -- OmegaANCHOR fresh observations beyond exhaustive reach: exact orbit length of uniformly drawn
   states of F(a,b) = (b, a + beta b + c b^2 + d b^3) mod p^k (walk until return).
   usage: sample_lengths2 p k beta c d n seed     prints one length per line */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t s64;
static uint64_t rnd(void) { s64 ^= s64 << 13; s64 ^= s64 >> 7; s64 ^= s64 << 17; return s64; }
static uint64_t uni(uint64_t q) { uint64_t lim = UINT64_MAX - UINT64_MAX % q, r; do r = rnd(); while (r >= lim); return r % q; }
int main(int argc, char **argv) {
    uint64_t p = strtoull(argv[1], 0, 10); int k = atoi(argv[2]);
    long long beta = atoll(argv[3]), c = atoll(argv[4]), d = atoll(argv[5]); long n = atol(argv[6]);
    s64 = strtoull(argv[7], 0, 10) * 0x9E3779B97F4A7C15ULL | 1;
    uint64_t q = 1; for (int i = 0; i < k; i++) q *= p;
    uint64_t B = ((beta % (long long)q) + q) % q, C = ((c % (long long)q) + q) % q, D = ((d % (long long)q) + q) % q;
    for (int w = 0; w < 64; w++) rnd();
    for (long i = 0; i < n; i++) {
        uint64_t a0 = uni(q), b0 = uni(q), a = a0, b = b0, len = 0;
        do { u128 b2 = (u128)b * b % q;
             uint64_t nb = (uint64_t)(((u128)a + (u128)B * b + (u128)C * b2 + (u128)D * (b2 * b % q)) % q);
             a = b; b = nb; len++; } while (a != a0 || b != b0);
        printf("%llu\n", (unsigned long long)len);
    }
    return 0;
}
