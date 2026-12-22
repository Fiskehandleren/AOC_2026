from typing import override

from base import Solution


class DayOneSolution(Solution):
    numbers = None
    counter = None

    @override
    def preprocess_input(self) -> None:

        with open(self.input_path, "r") as f:
            numbers = f.readlines()

        self.numbers = [int(number.strip()) for number in numbers]

    def create_cache(self) -> None:
        if self.numbers is None:
            raise ValueError("Run preprocess_input")

        self.counter = {}

        for number in self.numbers:
            if number in self.counter:
                self.counter[number] += 1
            else:
                self.counter[number] = 0

    @override
    def solve_first_problem(self) -> None:
        if self.counter is None:
            self.create_cache()

        top_3 = sorted(self.counter.items(), key=lambda x: x[1], reverse=True)[:3]
        print(top_3[0][0] * top_3[1][0] * top_3[2][0])

    @override
    def solve_second_problem(self) -> None:
        if self.counter is None:
            self.create_cache()

        second = sorted(self.counter.items(), key=lambda x: x[1], reverse=False)[:3]

        print(second[0][0] * second[1][0] * second[2][0])


if __name__ == "__main__":
    day_one = DayOneSolution()
    day_one.run_solutions()
