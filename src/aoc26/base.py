import inspect
from abc import abstractmethod
from pathlib import Path


class Solution:
    def __init__(self) -> None:

        self.input_path = (
            Path(inspect.getfile(type(self))).resolve().parent / "input.txt"
        )

        self.preprocess_input()

    @abstractmethod
    def preprocess_input(self) -> None:
        pass

    @abstractmethod
    def solve_first_problem(self) -> None:
        pass

    @abstractmethod
    def solve_second_problem(self) -> None:
        pass

    def run_solutions(self) -> None:
        self.solve_first_problem()
        self.solve_second_problem()
