from base import Solution


class DayTwoSolution(Solution):
    instructions = None
    program = "roygbv"
    n = len(program)

    def preprocess_input(self) -> None:
        with open(self.input_path, "r") as f:
            self.instructions = f.readline()

    def solve_using_instruction(self, instructions: str) -> int:
        total_distance = 0
        current_pointer = 0
        for idx, instruction in enumerate(instructions):
            # print(f"{instruction=}, {idx=}")
            i = current_pointer
            while True:
                if i == current_pointer:
                    i += 1
                    continue
                if instruction == self.program[i % 6]:
                    distance_jumped = i - current_pointer
                    # print(f"Travel from {current_pointer} to {i}, {distance_jumped=}")
                    current_pointer = i
                    total_distance += distance_jumped
                    break
                i += 1

        return total_distance

    @staticmethod
    def find_best_next_instruction(location: int, vocab: list[int]) -> int:
        if location in vocab:
            return location
        else:
            return DayTwoSolution.find_best_next_instruction((location - 1) % 6, vocab)

    def solve_first_problem(self) -> None:
        if self.instructions is None:
            raise ValueError("Run preprocess_input")
        print(
            f"1st part solution is: {self.solve_using_instruction(self.instructions)}"
        )

    def solve_second_problem(self) -> None:
        if self.instructions is None:
            raise ValueError("Run preprocess_input")
        lookup = {val: key for key, val in enumerate(self.program)}

        instruction_counter = {}
        for number in self.instructions:
            index_val = lookup[number]
            if index_val in instruction_counter:
                instruction_counter[index_val] += 1
            else:
                instruction_counter[index_val] = 1

        # print(instruction_counter)

        # we start from 'r'
        current_char_index = 0

        solution_list = []
        while True:
            avail_vocab = [
                lookup[x]
                for x in self.instructions
                if instruction_counter[lookup[x]] > 0
            ]
            if len(avail_vocab) == 0:
                break

            next_best = DayTwoSolution.find_best_next_instruction(
                current_char_index, avail_vocab
            )
            # print(f"{current_char_index=} {avail_vocab=}, {next_best=}")
            solution_list.append(next_best)
            current_char_index = next_best
            instruction_counter[next_best] -= 1

        solution_string = "".join([self.program[x] for x in solution_list])
        print(f"2nd part solution is: {self.solve_using_instruction(solution_string)}")


if __name__ == "__main__":
    day_one = DayTwoSolution()
    day_one.run_solutions()
