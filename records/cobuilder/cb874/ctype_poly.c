/* CB-874: cycle type of F(u, v) = (v, u + v + 2 f(v)) on (Z/m)^2, f(v) = c0 + c1 v + c2 v^2 + c3 v^3 + c4 v^4 + c5 v^5.
   usage: ctype_poly m c0 c1 c2 c3 c4 [c5] -> "length count" pairs; prints NOTPERM if F is not a bijection */
#include <stdio.h>
#include <stdlib.h>
int main(int c, char **a) {
  long m = atol(a[1]), co[6] = {0}, N, i;
  for (i = 0; i < 6 && i + 2 < c; i++) co[i] = ((atol(a[i + 2]) % m) + m) % m;
  N = m * m;
  long *f = malloc(m * sizeof(long)); char *seen = calloc(N, 1); long *cnt = calloc(N + 1, sizeof(long));
  for (i = 0; i < m; i++) { long p = 1, s = 0; for (int t = 0; t < 6; t++) { s = (s + co[t] * p) % m; p = p * i % m; } f[i] = s; }
  for (long x0 = 0; x0 < N; x0++) {
    if (seen[x0]) continue;
    long x = x0, L = 0;
    while (!seen[x]) { seen[x] = 1; long u = x / m, v = x % m; x = v * m + (u + v + 2 * f[v]) % m; L++; }
    if (x != x0) { printf("NOTPERM\n"); return 0; }
    cnt[L]++;
  }
  for (i = 1; i <= N; i++) if (cnt[i]) printf("%ld %ld\n", i, cnt[i]);
  return 0;
}
