import sys
from pathlib import Path


FORBIDDEN_CHARS = {" ", "'", ",", "-"}
PUPIL_CHAR = "•"
LIP_CHAR = ";"
POLKADOT_CHAR = "O"
SLACK = 20

def read_ascii_art(path: Path) -> str:
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def find_eye_line(lines: list[str]) -> int:
    for i in range(len(lines) // 2):
        pupil_count = lines[i].count(PUPIL_CHAR)

        if pupil_count >= 2:
            return i


def get_pupil_columns(line: str) -> list[int]:
    pupil_cols = []

    for j, char in enumerate(line):
        if char == PUPIL_CHAR:
            pupil_cols.append(j)

    return pupil_cols


def find_lip_range(
    lip_line: str,
    eye_left: int,
    eye_right: int
) -> tuple[int, int]:
    lip_cols = []

    for j, char in enumerate(lip_line):
        if char in FORBIDDEN_CHARS:
            continue

        if j < eye_left - SLACK or j > eye_right + SLACK:
            continue

        if char == LIP_CHAR:
            lip_cols.append(j)

    return min(lip_cols), max(lip_cols)


def count_polkadots(
    lines: list[str],
    lip_start: int,
    lip_end: int
) -> tuple[int, int]:
    inside_polkadot = 0
    outside_polkadot = 0

    for line in lines:
        for j, char in enumerate(line):
            if char != POLKADOT_CHAR:
                continue

            if lip_start <= j <= lip_end:
                inside_polkadot += 1
            else:
                outside_polkadot += 1

    return inside_polkadot, outside_polkadot


def compute_polkadot_score(ascii_art: str) -> int:
    lines = ascii_art.split("\n")

    eye_line_index = find_eye_line(lines)
    pupil_cols = get_pupil_columns(lines[eye_line_index])

    num_pupil_characters = len(pupil_cols)
    eye_left = min(pupil_cols)
    eye_right = max(pupil_cols)

    lip_start, lip_end = find_lip_range(
        lines[eye_line_index + 1],
        eye_left,
        eye_right
    )

    inside_polkadot, outside_polkadot = count_polkadots(
        lines,
        lip_start,
        lip_end
    )

    print("outside_polkadot", outside_polkadot)
    print("inside_polkadot", inside_polkadot)
    print("num_pupil_characters", num_pupil_characters)

    return outside_polkadot + inside_polkadot * num_pupil_characters


def get_input_path() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])

    return Path(__file__).parent / "art.txt"


def main() -> None:
    path = get_input_path()
    ascii_art = read_ascii_art(path)

    score = compute_polkadot_score(ascii_art)
    print(score)


if __name__ == "__main__":
    main()