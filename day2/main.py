from collections import Counter
from pathlib import Path
from typing import Optional

DISTANCES = {letter: idx for idx, letter in enumerate("roygbv")}


def get_distance(letter: str, current_pos: int) -> int:
    return (DISTANCES[letter] - current_pos - 1) % len(DISTANCES) + 1


class RearrangeableProgram:
    def __init__(self, program: str):
        self._waypoint_counts = Counter(program)

    def furthest_possible_distance(self, current_pos: int) -> Optional[int]:
        if len(self._waypoint_counts) == 0:
            return None

        distance, furthest_waypoint = max(
            (get_distance(wp, current_pos), wp) for wp in self._waypoint_counts
        )

        self._waypoint_counts[furthest_waypoint] -= 1
        if self._waypoint_counts[furthest_waypoint] == 0:
            del self._waypoint_counts[furthest_waypoint]

        return distance


def main() -> None:
    input_lines = Path("input/input.txt").read_text("utf-8").strip().split("\n")
    program = input_lines[0]
    current_position = 0

    for letter in program:
        distance = get_distance(letter, current_position)
        current_position += distance

    print(current_position)

    rearrangeable_program = RearrangeableProgram(program)
    current_position = 0
    while furthest_distance := rearrangeable_program.furthest_possible_distance(
        current_position
    ):
        current_position += furthest_distance

    print(current_position)


if __name__ == "__main__":
    main()
