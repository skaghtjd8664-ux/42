import math

Coord = tuple[float, float, float]


def get_player_pos() -> Coord:
    prompt: str = "Enter new coordinates as floats in format 'x,y,z': "
    while True:
        text: str = input(prompt)
        try:
            x_str, y_str, z_str = text.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        values: list[float] = []
        valid: bool = True
        for raw in (x_str, y_str, z_str):
            part: str = raw.strip()
            try:
                values.append(float(part))
            except ValueError as err:
                print(f"Error on parameter '{part}': {err}")
                valid = False
                break
        if valid:
            return (values[0], values[1], values[2])


def distance(a: Coord, b: Coord) -> float:
    """Return the Euclidean distance between two 3D points."""
    return math.sqrt((b[0] - a[0]) ** 2
                     + (b[1] - a[1]) ** 2
                     + (b[2] - a[2]) ** 2)


def main() -> None:
    """Get two positions, show the first one and the distances."""
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    first: Coord = get_player_pos()
    print(f"Got a first tuple: {first}")
    x, y, z = first
    print(f"It includes: X={x}, Y={y}, Z={z}")
    center: Coord = (0.0, 0.0, 0.0)
    print(f"Distance to center: {round(distance(center, first), 4)}")
    print()
    print("Get a second set of coordinates")
    second: Coord = get_player_pos()
    print("Distance between the 2 sets of coordinates: "
          f"{round(distance(first, second), 4)}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted, exiting.")
