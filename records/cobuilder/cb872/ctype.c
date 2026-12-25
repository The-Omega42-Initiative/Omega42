/* CB-872: cycle type of the relative world F(u, v) = (v, u + v + 2 e v^r) on (Z/m)^2.
   usage: ctype m r e  -> prints "length count" pairs of the cycle type */
#include <stdio.h>
#include <stdlib.h>
int main(int c, char **a) {
  long m = atol(a[1]), r = atol(a[2]), e = atol(a[3]), N = m * m, i;
  long *pw = malloc(m * sizeof(long)); char *seen = calloc(N, 1);
  long *cnt = calloc(N + 1, sizeof(long));
  for (i = 0; i < m; i++) { long p = 1; for (int t = 0; t < r; t++) p = p * i % m; pw[i] = p; }
  for (long x0 = 0; x0 < N; x0++) {
    if (seen[x0]) continue;
    long x = x0, L = 0;
    while (!seen[x]) { seen[x] = 1; long u = x / m, v = x % m; x = v * m + (u + v + 2 * e % m * pw[v]) % m; L++; }
    cnt[L]++;
  }
  for (i = 1; i <= N; i++) if (cnt[i]) printf("%ld %ld\n", i, cnt[i]);
  return 0;
}
