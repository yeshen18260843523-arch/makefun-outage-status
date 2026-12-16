import os

STATUS = (
    "We are down, we know why, coffee is involved, and the fix is already "
    "rolling out—please refresh in ten minutes, not ten seconds."
)


def publish_status():
    if not 110 <= len(STATUS) <= 138:
        raise ValueError("status line must stay within 110-138 characters")
    if "we know why" not in STATUS or "rolling out" not in STATUS:
        raise ValueError("status must name both cause-awareness and the fix")
    if STATUS.index("ten minutes") > STATUS.index("ten seconds"):
        raise ValueError("the calm wait must precede the impatient one")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as page:
        page.write(STATUS)
    print(len(STATUS))


if __name__ == "__main__":
    publish_status()
