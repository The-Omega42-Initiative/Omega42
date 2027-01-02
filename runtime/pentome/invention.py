"""Finite Newton synthesis of deviations from T(a,b) on the mod-9 plane."""
from math import comb

POINTS = [(a,b) for a in range(9) for b in range(9)]


def predict(terms, a, b):
    return (a+b+sum(c*comb(a,i)*comb(b,j) for i,j,c in terms)) % 9


def discover(values):
    """Use total degree <= 5. Reserve a+b > 5 until coefficients are frozen."""
    table = dict(zip(POINTS, values))
    training = sorted((p for p in POINTS if sum(p)<=5),key=lambda p:(sum(p),p))
    held = [p for p in POINTS if sum(p)>5]
    terms, steps = [], []
    for a,b in training:
        guess = predict(terms,a,b)
        delta = (table[a,b]-guess)%9
        if delta:
            terms.append([a,b,delta])
            steps.append(dict(point=[a,b],before=guess,observed=table[a,b],term=terms[-1]))
    if any(predict(terms,*p)!=table[p] for p in training):
        raise ArithmeticError("triangular reconstruction failed")
    errors = [[a,b,predict(terms,a,b),table[a,b]] for a,b in held
              if predict(terms,a,b)!=table[a,b]]
    # Test the observed transition independently of the hypothesis.
    reversible = all(len({table[a,b] for a in range(9)})==9 for b in range(9))
    return dict(status="refuted" if errors else "verified on all 81 states",
                rule="(b, a+b+sum(c*binom(a,i)*binom(b,j))) mod 9",
                terms_ijc=terms, revisions=steps, training=len(training),
                held_out=len(held), errors=errors, observed_reversible=reversible,
                accepted=not errors, scope="supplied table, first output stipulated b, canonical representatives 0..8 only")
