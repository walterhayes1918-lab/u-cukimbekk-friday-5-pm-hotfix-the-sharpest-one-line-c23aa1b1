"""Friday 5 PM Hotfix entry: a single commit subject, saved as entry.txt."""

COMMIT_SUBJECT = "hotfix: checkout 500s fixed, weekend reinstated"


def emit() -> None:
    # Commit subjects stay on one line and under the usual 72-column guide.
    assert "\n" not in COMMIT_SUBJECT and len(COMMIT_SUBJECT) <= 72
    payload = COMMIT_SUBJECT.encode("utf-8") + b"\n"
    with open("entry.txt", "wb") as sink:
        sink.write(payload)


if __name__ == "__main__":
    emit()
