waypoints = "roygbv"


def opt_prog(prog: str) -> str:
    new_prog = [prog[0]]

    return "".join(new_prog)


def main() -> None:
    with open("prog01.txt") as f:
        prog = f.read().strip()

    distance = 0
    pos = 0
    for c in prog:
        if c in waypoints[pos + 1 :]:
            p = waypoints.index(c, pos)
            distance += p - pos
            pos = p
        else:
            p = waypoints.index(c)
            distance += len(waypoints) - pos + p
            pos = p
    print(distance)


if __name__ == "__main__":
    main()
