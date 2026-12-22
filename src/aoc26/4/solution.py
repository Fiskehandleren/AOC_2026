from pathlib import Path
from typing import override

import numpy as np

from aoc26.base import Solution


def load_array_from_text(path: Path) -> list[str]:
    with open(path, "r") as f:
        file = f.readlines()

    rows = [line.replace("\n", "") for line in file]

    return rows


class DayThreeSolution(Solution):
    matrix: str

    @override
    def preprocess_input(self) -> None:
        self.barcodes: list[str] = load_array_from_text(self.input_path)

    @override
    def solve_first_problem(self) -> None:
        lengths = []
        for barcode in self.barcodes:
            lengths.append(self.solve_barcode(barcode))

        print(f"overall solution is {sum(lengths)}")

    def solve_barcode(self, barcode: str) -> int:
        n = len(barcode)

        for i in range(1, 1 + n):
            padding = -n % i  # ?s needed to fill the last row
            data = list(barcode) + ["?"] * padding
            matrix = np.array(data).reshape(-1, i)

            # print(f"{data=}")

            unique_col_vals = [np.unique(col) for col in matrix.T]
            if all(
                (len(x) == 2 and "?" in x) or (len(x) == 1) for x in unique_col_vals
            ):
                # print(f"solution is {i=}")
                return i

        raise ValueError("Huh??")

    def solve_second_problem(self) -> None:
        big_barcode = "".join(self.barcodes)
        print(self.solve_barcode(big_barcode))


if __name__ == "__main__":
    day_one = DayThreeSolution()
    day_one.run_solutions()
