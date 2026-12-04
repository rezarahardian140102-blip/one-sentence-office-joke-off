from pathlib import Path


JOKE = "My performance review ended in a compromise: my boss agreed to a three percent raise, and I agreed to release one intern."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
