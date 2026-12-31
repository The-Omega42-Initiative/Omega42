"""CB-663 check: count workflow steps that carry a 'run' key in omega42-ci.yml.

Standard library only. A step is a list item at the step indentation under a
job's 'steps:' key; it counts if it has a 'run' key at its own mapping level
(either on the dash line or on a following line at the item's key indentation).
Usage: python3 -I cb663_ci_step_count.py <commit> [<commit> ...]
"""
import subprocess
import sys


def count_run_steps(text):
    lines = text.splitlines()
    total = 0
    per_job = {}
    job = None
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        ind = len(line) - len(line.lstrip())
        if ind == 2 and stripped.endswith(':') and not stripped.startswith('-'):
            job = stripped[:-1]
        if stripped == 'steps:':
            steps_ind = ind
            i += 1
            item_ind = None
            cur_has_run = False
            in_item = False
            while i < n:
                l2 = lines[i]
                s2 = l2.strip()
                if not s2 or s2.startswith('#'):
                    i += 1
                    continue
                ind2 = len(l2) - len(l2.lstrip())
                if ind2 <= steps_ind:
                    break
                if s2.startswith('- ') and (item_ind is None or ind2 == item_ind):
                    if in_item and cur_has_run:
                        total += 1
                        per_job[job] = per_job.get(job, 0) + 1
                    item_ind = ind2
                    in_item = True
                    cur_has_run = s2[2:].startswith('run:')
                elif in_item and ind2 == item_ind + 2 and s2.startswith('run:'):
                    cur_has_run = True
                i += 1
            if in_item and cur_has_run:
                total += 1
                per_job[job] = per_job.get(job, 0) + 1
            continue
        i += 1
    return total, per_job


if __name__ == '__main__':
    for c in sys.argv[1:]:
        txt = subprocess.run(['git', 'show', c + ':.github/workflows/omega42-ci.yml'],
                             capture_output=True, text=True, check=True).stdout
        tot, per = count_run_steps(txt)
        print(c, 'run-steps', tot, 'jobs', len(per), per)
