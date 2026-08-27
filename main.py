import sys


def solve() -> None:
    header = sys.stdin.readline().split()
    if len(header) < 2:
        return

    test_cases = int(header[0])
    answers = []

    for _ in range(test_cases):
        string = sys.stdin.readline().strip()
        frequencies = [0] * 26
        for character in string:
            frequencies[ord(character) - ord("a")] += 1

        previous_is_heavy = None
        alternates = True
        for character in string:
            is_heavy = frequencies[ord(character) - ord("a")] > 1
            if previous_is_heavy is not None and is_heavy == previous_is_heavy:
                alternates = False
                break
            previous_is_heavy = is_heavy

        answers.append("T" if alternates else "F")

    print("\n".join(answers))


if __name__ == "__main__":
    solve()
