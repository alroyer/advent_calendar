WAYPOINTS = "roygbv"
LEN = len(WAYPOINTS)


def distance(from_point: str, to_point: str) -> int:
    dist = WAYPOINTS.index(to_point) - WAYPOINTS.index(from_point)
    if dist < 0:
        dist += LEN
    elif dist == 0:
        dist = LEN
    return dist


def main() -> None:
    with open("input01.txt") as f:
        prog = f.read().strip()
    final = ""
    total_distance = 0

    while prog:
        dists = {}
        for c in set(prog):
            dists[c] = distance(final[-1] if final else "r", c)
        max_dist = max(dists, key=lambda x: dists[x])
        final += max_dist
        total_distance += dists[max_dist]
        prog = prog.replace(max_dist, "", 1)

    print(final)
    print(total_distance)


if __name__ == "__main__":
    main()
