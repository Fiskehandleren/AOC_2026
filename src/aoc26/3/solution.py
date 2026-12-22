from pathlib import Path
from typing import NamedTuple, override

import numpy as np
from numpy.typing import NDArray

from aoc26.base import Solution


def load_array_from_text(path: Path) -> NDArray:
    with open(path, "r") as f:
        file = f.readlines()
    result = []
    for line in file:
        row = list(line.replace("\n", ""))
        result.append(row)

    return np.array(result)


class Square(NamedTuple):
    upper_left: tuple[int, int]
    upper_right: tuple[int, int]
    lower_left: tuple[int, int]
    lower_right: tuple[int, int]


class DayThreeSolution(Solution):
    matrix: NDArray | None = None

    @override
    def preprocess_input(self) -> None:
        self.matrix = load_array_from_text(self.input_path)

    def in_bounds(self, row: int, col: int) -> bool:
        if self.matrix is None:
            raise ValueError("Run preprocesing")
        rows, cols = self.matrix.shape
        return 0 <= row < rows and 0 <= col < cols

    def is_normal_square(self, i, j, k) -> bool:
        if self.matrix is None:
            raise ValueError("Run preprocesing")
        try:
            upper_left = self.matrix[i][j] == "#"
            upper_right = self.matrix[i][j + k] == "#"
            lower_left = self.matrix[i + k][j] == "#"
            lower_right = self.matrix[i + k][j + k] == "#"

            return lower_left and lower_right and upper_left and upper_right
        except IndexError:
            return False

    def is_rotated_square(self, i, j, k) -> int:
        if self.matrix is None:
            raise ValueError("Run preprocesing")
        number_of_squares = 0
        for z in range(1, self.matrix.shape[0]):
            try:
                upper_left = self.matrix[i][j] == "#"
                upper_right = self.matrix[i + z][j + k - z] == "#"
                lower_right = self.matrix[i + k][j + k - z - 1] == "#"
                lower_left = self.matrix[i + k - z][j - z] == "#"

                number_of_squares += (
                    lower_left and lower_right and upper_left and upper_right
                )
            except IndexError:
                continue
        return number_of_squares

    @override
    def solve_first_problem(self) -> None:
        if self.matrix is None:
            raise ValueError("Run preprocesing")

        n = self.matrix.shape[0]

        number_of_squares = 0

        for i in range(n):
            for j in range(n):
                found_corner = self.matrix[i][j] == "#"
                if not found_corner:
                    continue
                # we can then check every other corner
                for k in range(1, n):
                    number_of_squares += int(self.is_normal_square(i, j, k))

        print(number_of_squares)

    def in_bounds(self, row: int, col: int) -> bool:
        if self.matrix is None:
            raise ValueError("Run preprocesing")
        rows, cols = self.matrix.shape
        return 0 <= row < rows and 0 <= col < cols

    def solve_second_problem(self) -> None:
        if self.matrix is None:
            raise ValueError("Run preprocesing")

        n = self.matrix.shape[0]

        number_of_squares = 0

        for i in range(n):
            for j in range(n):
                found_corner = self.matrix[i][j] == "#"
                if not found_corner:
                    continue

                for k in range(1, n):
                    for l in range(n):
                        try:
                            right_upper = (
                                self.in_bounds(i + k, j - l)
                                and self.matrix[i + k][j - l] == "#"
                            )
                            right_lower = (
                                self.in_bounds(i + k + l, j - l + k)
                                and self.matrix[i + k + l][j - l + k] == "#"
                            )
                            left_lower = (
                                self.in_bounds(i + l, j + k)
                                and self.matrix[i + l][j + k] == "#"
                            )

                            number_of_squares += int(
                                right_upper and right_lower and left_lower
                            )
                        except:
                            continue

        print(number_of_squares)


if __name__ == "__main__":
    day_one = DayThreeSolution()
    day_one.run_solutions()
