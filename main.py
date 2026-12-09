"""Friday 5 PM Hotfix entry: a single commit subject, saved as entry.txt."""

import os

COMMIT_SUBJECT = "hotfix: checkout 500s fixed, weekend reinstated"


def emit() -> None:
    # Commit subjects stay on one line and under the usual 72-column guide.
    assert "\n" not in COMMIT_SUBJECT and len(COMMIT_SUBJECT) <= 72
    payload = COMMIT_SUBJECT.encode("utf-8") + b"\n"
    # The grader runs from a read-only root; its output folder is the writable home.
    destination = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(destination, "wb") as sink:
        sink.write(payload)


if __name__ == "__main__":
    emit()
