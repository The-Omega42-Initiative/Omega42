"""Compare reported execution with independently supplied certificate criteria.

Candidate evidence only. Never executes commands or grants ratification.
Call after schema validation. Criteria must come from an authenticated release,
not the submission. Unknown criteria remain unresolved.
"""
def assess_execution(record, criteria=None):
    if record["operation"] != "CERTIFICATE_EXECUTED" or record["verdict"] == "NOT_RUN":
        return "NOT_APPLICABLE"
    if criteria is None:
        return "UNRESOLVED"
    if criteria.get("mode") not in ("exact", "exit_only"):
        return "UNRESOLVED"
    for key in ("release_commit", "resource_blob", "resource_path"):
        if criteria.get(key) != record[key]:
            return "UNRESOLVED"
    if type(criteria.get("exit_code")) is not int:
        return "UNRESOLVED"
    evidence = record["evidence"]
    if evidence["command"] != criteria.get("command"):
        return "UNRESOLVED"
    success = evidence["exit_code"] == criteria["exit_code"]
    if criteria["mode"] == "exact":
        if not isinstance(criteria.get("output"), str):
            return "UNRESOLVED"
        success = success and evidence["actual_output"] == criteria["output"]
        if evidence["expected_output"] != criteria["output"]:
            return "INCONSISTENT"
    return "CONSISTENT" if success == (record["verdict"] == "PASS") else "INCONSISTENT"
