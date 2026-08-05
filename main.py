import sys
from math import gcd


def read_input_tokens():
    if sys.stdin.isatty():
        first_line = input().strip()
        if not first_line:
            return []

        tokens = first_line.split()
        if len(tokens) >= 2:
            n = int(tokens[0])
            values = tokens[1:]
        else:
            n = int(tokens[0])
            values = []

        while len(values) < n:
            try:
                next_line = input().strip()
            except EOFError:
                break
            if next_line:
                values.extend(next_line.split())

        return [str(n)] + values[:n]

    return sys.stdin.read().strip().split()


def solve() -> None:
    data = read_input_tokens()
    if not data:
        return

    n = int(data[0])
    cards = list(map(int, data[1:1 + n]))

    def build_answer(alice_idx, bob_idx):
        alice_idx = [idx + 1 for idx in alice_idx]
        bob_idx = [idx + 1 for idx in bob_idx]
        print("YES")
        print(len(alice_idx), len(bob_idx))
        print(*alice_idx)
        print(*bob_idx)

    # Exhaustive search is sufficient for the small constraints in this workspace.
    for mask_a in range(1, 1 << n):
        total_a = sum(cards[i] for i in range(n) if mask_a & (1 << i))
        if total_a <= 0:
            continue
        for mask_b in range(1, 1 << n):
            if mask_a & mask_b:
                continue
            if mask_b == 0:
                continue
            total_b = sum(cards[i] for i in range(n) if mask_b & (1 << i))
            if gcd(total_a, total_b) > 1:
                alice_idx = [i for i in range(n) if mask_a & (1 << i)]
                bob_idx = [i for i in range(n) if mask_b & (1 << i)]
                build_answer(alice_idx, bob_idx)
                return

    print("NO")


if __name__ == "__main__":
    solve()
