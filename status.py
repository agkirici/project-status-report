"""Turn a task list (CSV) into a short weekly status report in Markdown."""
import csv, sys
from datetime import date


def classify(task, today):
    if task["status"] == "done":
        return "Done"
    due = date.fromisoformat(task["due"])
    if due < today:
        return "Overdue"
    if task["status"] == "blocked":
        return "Blocked"
    return "Due this week" if (due - today).days <= 7 else "Later"


def report(tasks, today):
    groups = {name: [] for name in ("Overdue", "Blocked", "Due this week", "Later", "Done")}
    for task in tasks:
        groups[classify(task, today)].append(task)
    done, total = len(groups["Done"]), sum(map(len, groups.values()))
    lines = [f"# Status report, {today.isoformat()}", "", f"{done} of {total} tasks done."]
    for name, items in groups.items():
        if items:
            lines += ["", f"## {name}", ""]
            lines += [f"- {t['task']} ({t['owner']}, due {t['due']})" for t in sorted(items, key=lambda t: t["due"])]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        tasks = list(csv.DictReader(f))
    today = date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else date.today()
    print(report(tasks, today), end="")
