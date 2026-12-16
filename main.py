import os

STATUS_LINE = "Status: the servers are taking a union-mandated nap; your data is safe and we're back with news in fifteen minutes."


def check_status(line):
    if len(line) > 140:
        raise ValueError("status page line exceeds 140 characters")
    if not line.startswith("Status:"):
        raise ValueError("a status update must announce itself")
    if "data is safe" not in line:
        raise ValueError("users need the reassurance before the timeline")
    if line.index("nap") > line.index("fifteen minutes"):
        raise ValueError("the nap must be announced before the next update")


def publish():
    check_status(STATUS_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as page:
        page.write(STATUS_LINE)


if __name__ == "__main__":
    publish()
