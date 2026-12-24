# Answer key (published after the pilot run, CB-825)

SHA-256 of the two lines below plus trailing newlines, as committed in PROTOCOL.md: 2947d99f738444b29e981b7de7c4f3b77c16083a7863e712112af6d1d5792ea0

```
779a61fd9edfaf24775ffa7d78ace045
H1=1944 of 2556 pairs (exactly those with j-i not divisible by 4); H2=53 erasures (19 known phases always meet two classes mod 4; the 18 phases of one class do not)
```

Recompute: the salt line, a newline, the key line and a newline, hashed with SHA-256. The key was computed exhaustively over the 729 states and 2556 pairs (CB-825 session).
