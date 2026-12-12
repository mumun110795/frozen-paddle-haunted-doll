import os

LINE = (
    "Restart hit mid-auction: my paddle froze raised, "
    "the auctioneer smiled, rivals went silent, the gavel fell, "
    "and I owned a haunted doll for $4,800."
)


def main() -> None:
    # The paddle stayed up; the gavel did the rest.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
