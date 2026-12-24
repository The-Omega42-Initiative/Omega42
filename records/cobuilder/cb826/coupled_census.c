/* CB-826: orbit census of two Fibonacci worlds coupled by h = eps*b*d, modulo m. Usage: coupled_census m eps */
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
  long m = atol(argv[1]), eps = atol(argv[2]); long n = m * m * m * m;
  unsigned char *seen = calloc(n, 1); long *hist = calloc(64 * m * m + 2, sizeof(long)); long maxlen = 64 * m * m + 1, orbits = 0;
  for (long s = 0; s < n; s++) {
    if (seen[s]) continue;
    long a = s / (m * m * m), b = (s / (m * m)) % m, c = (s / m) % m, d = s % m, len = 0, x = s;
    while (!seen[x]) { seen[x] = 1; long h = (eps * b % m) * d % m; long na = b, nb = (a + b + h) % m, nc = d, nd = (c + d + h) % m;
      a = na; b = nb; c = nc; d = nd; x = ((a * m + b) * m + c) * m + d; len++; }
    if (len <= maxlen) hist[len]++; orbits++;
  }
  printf("m=%ld eps=%ld orbits=%ld :", m, eps, orbits);
  for (long l = 1; l <= maxlen; l++) if (hist[l]) printf(" %ld:%ld", l, hist[l]);
  printf("\n"); return 0;
}
