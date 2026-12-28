import os

ENTRY = (
    "In my defense, you bought me for six dollars at a gas station, "
    "then held me into that sideways gust like I'd been issued by "
    "the Coast Guard for a rescue at sea."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
