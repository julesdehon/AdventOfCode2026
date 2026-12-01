from collections import defaultdict
from pathlib import Path


def main() -> None:
    input_lines = Path("input/input.txt").read_text("utf-8").strip().split("\n")
    container_ids = [int(line) for line in input_lines]
    id_counts: dict[int, int] = defaultdict(int)
    for container_id in container_ids:
        id_counts[container_id] += 1

    least_to_most_common_ids = [
        container_id
        for container_id, _ in sorted(id_counts.items(), key=lambda x: x[1])
    ]
    (contraptions, gizmos, apparatuses) = least_to_most_common_ids[-3:]
    print(contraptions * gizmos * apparatuses)

    (thingamabobs, thingamajigs, screws) = least_to_most_common_ids[:3]
    print(thingamabobs * thingamajigs * screws)


if __name__ == "__main__":
    main()
