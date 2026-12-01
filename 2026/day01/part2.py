def main() -> None:
    ids = []
    with open("input1.txt", "r") as f:
        for line in f:
            ids.append(int(line.strip()))

    count = {}
    for id in set(ids):
        count[id] = ids.count(id)
    least_three = sorted(count.items(), key=lambda x: x[1])[0:3]
    total = 1
    for id, _ in least_three:
        total *= id
    print(total)


if __name__ == "__main__":
    main()
