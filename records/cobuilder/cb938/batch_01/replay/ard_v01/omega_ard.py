"""Provisional Omega42 Adaptive Research Dispatch; no execution or release authority."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Task:
    id: str
    critical: bool
    priority: int
    status: str = 'open'
    deps: tuple = ()
    requires: tuple = ()
    cost: int = 1


def dispatch(tasks, capabilities, budget, authorized=False):
    """Pure dispatch: verified dependencies only; persistent visible gate blockers."""
    tasks = tuple(tasks)
    if type(budget) is not int or budget < 0 or type(authorized) is not bool:
        raise ValueError('invalid budget or authorization')
    by = {t.id: t for t in tasks}
    if len(by) != len(tasks):
        raise ValueError('duplicate task id')
    for t in tasks:
        if (not t.id or type(t.critical) is not bool or type(t.priority) is not int
            or type(t.cost) is not int or t.cost < 1
            or t.status not in ('open', 'blocked', 'submitted', 'verified')
            or any(d not in by for d in t.deps)):
            raise ValueError('invalid task')
    visiting, done = set(), set()
    def visit(k):
        if k in visiting:
            raise ValueError('dependency cycle')
        if k not in done:
            visiting.add(k)
            for d in by[k].deps:
                visit(d)
            visiting.remove(k)
            done.add(k)
    for k in by:
        visit(k)
    caps = set(capabilities)
    blockers, ready = {}, []
    for t in sorted(tasks, key=lambda t: t.id):
        if t.status == 'verified':
            if any(by[d].status != 'verified' for d in t.deps):
                raise ValueError('verified task has unverified dependency')
            continue
        reasons = []
        if t.status != 'open':
            reasons.append(t.status)
        reasons.extend('dependency:' + d for d in sorted(t.deps) if by[d].status != 'verified')
        reasons.extend('capability:' + c for c in sorted(set(t.requires) - caps))
        if t.cost > budget:
            reasons.append('budget')
        if reasons:
            blockers[t.id] = reasons
        else:
            ready.append(t)
    ready.sort(key=lambda t: (not t.critical, -t.priority, t.id))
    gates = sorted(t.id for t in tasks if t.critical and t.status != 'verified')
    return {'next': ready[0].id if ready else None, 'blocked': blockers,
            'release_gates': gates, 'release_eligible': bool(tasks) and any(t.critical for t in tasks) and not gates and authorized}


def selftest():
    def need(ok):
        if not ok:
            raise RuntimeError('ARD regression')
    a = Task('CB215', True, 100, requires=('checkout',))
    b = Task('ARD', False, 999)
    c = Task('behavior', True, 90, deps=('CB215',))
    r = dispatch([a,b,c], [], 1, True)
    need(r['next'] == 'ARD' and r['release_gates'] == ['CB215','behavior'] and not r['release_eligible'])
    need(r['blocked']['CB215'] == ['capability:checkout'])
    need(dispatch([a,b,c], ['checkout'], 1)['next'] == 'CB215')
    need(dispatch([b,a,c], [], 1, True) == r)
    need(dispatch([a,b,c], ['checkout'], 0)['next'] is None)
    submitted = Task('CB215', True, 100, 'submitted')
    need(dispatch([submitted,c], [], 1, True)['next'] is None)
    verified = Task('CB215', True, 100, 'verified')
    need(dispatch([verified,c], [], 1)['next'] == 'behavior')
    cv = Task('behavior', True, 90, 'verified', ('CB215',))
    need(not dispatch([verified,cv], [], 1)['release_eligible'])
    need(dispatch([verified,cv], [], 1, True)['release_eligible'])
    need(not dispatch([], [], 1, True)['release_eligible'])
    need(not dispatch([b], [], 1, True)['release_eligible'])
    for bad in ([a,a], [c], [Task('x',True,1,deps=('x',))], [a,cv]):
        try:
            dispatch(bad, [], 1)
        except ValueError:
            pass
        else:
            raise RuntimeError('invalid graph accepted')
    print('ARD PASS 11 dispatch controls; 4 invalid graph controls')

if __name__ == '__main__':
    selftest()
