import math
from collections import Counter


def main() -> None:
    with open("input1.txt") as f:
        ids = [int(line) for line in f if line.strip()]

    least_three = sorted(Counter(ids).items(), key=lambda x: x[1])[:3]
    print(math.prod(id for id, _ in least_three))


if __name__ == "__main__":
    main()
