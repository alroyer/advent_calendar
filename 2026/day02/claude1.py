WAYPOINTS = "roygbv"


def distance(program: str) -> int:
    """Distance horaire pour suivre le programme, départ sur « r ».

    Chaque étape fait avancer d'au moins un waypoint : si la cible est
    déjà la position courante, on complète un tour complet (6).
    """
    index = {c: i for i, c in enumerate(WAYPOINTS)}
    n = len(WAYPOINTS)
    pos = 0
    total = 0
    for c in program:
        p = index[c]
        total += (p - pos) % n or n
        pos = p
    return total


def main() -> None:
    with open("input01.txt") as f:
        prog = f.read().strip()

    print(distance(prog))


if __name__ == "__main__":
    main()
