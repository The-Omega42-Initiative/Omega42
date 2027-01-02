def solve(kind, U, C, e, R, q):
    """Count fitting initial states and project them onto the query."""
    reports = [
        [(i, int(d)) for i, d in enumerate(record) if d != "."]
        for record in R
    ]
    tick = int(q[1:]) if q.startswith("x") else None
    last = max(9, tick or 0)
    count = 0
    values = set()
    for u in U:
        for c in C:
            for a in range(9):
                for b in range(9):
                    x, y = a, b
                    digits = [x]
                    for i in range(last):
                        s = u if i < c else -u
                        x, y = (s * y) % 9, (s * (x + y)) % 9
                        digits.append(x)

                    if kind == "T":
                        correct = sum(
                            all(digits[i] == d for i, d in report)
                            for report in reports
                        )
                        if correct < 2:
                            continue
                    elif sum(digits[i] != d for i, d in reports[0]) > e:
                        continue

                    count += 1
                    if tick is None:
                        values.add({"a": a, "b": b, "u": u, "c": c}[q])
                    else:
                        values.add(digits[tick])

    if not count:
        return 0, "NONE"
    return count, str(next(iter(values))) if len(values) == 1 else "OPEN"
