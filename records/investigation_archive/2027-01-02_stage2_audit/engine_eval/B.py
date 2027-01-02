def solve(kind, U, C, e, R, q):
    """Count consistent initial worlds and resolve the requested value."""
    observations = [
        [(i, int(digit)) for i, digit in enumerate(record) if digit != "."]
        for record in R
    ]
    count = 0
    answers = set()
    tick = int(q[1:]) if q.startswith("x") else None

    for u in U:
        for c in C:
            factors = [u if i < c else -u for i in range(9)]
            for a in range(9):
                for b in range(9):
                    x, y = a, b
                    timeline = [x]
                    for s in factors:
                        x, y = s * y % 9, s * (x + y) % 9
                        timeline.append(x)

                    if kind == "T":
                        correct = sum(
                            all(timeline[i] == d for i, d in source)
                            for source in observations
                        )
                        if correct < 2:
                            continue
                    elif sum(timeline[i] != d for i, d in observations[0]) > e:
                        continue

                    count += 1
                    if tick is None:
                        answers.add({"a": a, "b": b, "u": u, "c": c}[q])
                    else:
                        answers.add(timeline[tick])

    if not count:
        return 0, "NONE"
    return count, str(next(iter(answers))) if len(answers) == 1 else "OPEN"
