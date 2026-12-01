import math
from collections import Counter


def main() -> None:
    with open("input1.txt") as f:
        ids = [int(line) for line in f if line.strip()]

    top_three = Counter(ids).most_common(3)
    print(math.prod(id for id, _ in top_three))


if __name__ == "__main__":
    main()
