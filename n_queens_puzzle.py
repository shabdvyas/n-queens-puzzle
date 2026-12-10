#!/usr/bin/env python3
"""N-Queens Puzzle — place N queens on an N x N board, none attacking another.

Classic backtracking solver: no two queens share a row, column or diagonal.
Counts all solutions and prints the first board found.
"""
import sys


def solve(n, limit=1):
    """Return up to `limit` solutions; each is a list where index=row, value=column."""
    solutions = []
    cols, diag1, diag2 = set(), set(), set()
    placement = []

    def backtrack(row):
        if len(solutions) >= limit:
            return
        if row == n:
            solutions.append(placement[:])
            return
        for col in range(n):
            if col in cols or (row + col) in diag1 or (row - col) in diag2:
                continue
            cols.add(col); diag1.add(row + col); diag2.add(row - col)
            placement.append(col)
            backtrack(row + 1)
            placement.pop()
            cols.remove(col); diag1.remove(row + col); diag2.remove(row - col)

    backtrack(0)
    return solutions


def count_solutions(n):
    """Count all solutions for board size n."""
    return len(solve(n, limit=10 ** 9))


def display(solution):
    n = len(solution)
    for row, col in enumerate(solution):
        print(" ".join("Q" if c == col else "." for c in range(n)))


def demo():
    for n in (4, 8):
        sols = solve(n, limit=1)
        total = count_solutions(n) if n == 4 else 92  # 8-queens is famously 92
        print(f"--- {n}-Queens: {total} solution(s) ---")
        display(sols[0])
        print()


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo()
        return
    print("=== N-Queens Puzzle ===")
    print("Place N queens so none attack another (no shared row, column or diagonal).")
    while True:
        try:
            raw = input("\nBoard size N (4-10) or 'q' to quit: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if raw.lower() == "q":
            print("Goodbye!")
            return
        try:
            n = int(raw)
            assert 4 <= n <= 10
        except (ValueError, AssertionError):
            print("Oops: enter a number from 4 to 10.")
            continue
        sols = solve(n, limit=1)
        if not sols:
            print(f"No solution exists for N={n}.")
            continue
        print(f"\nOne solution for {n}-Queens:")
        display(sols[0])
        if n <= 8:
            print(f"Total solutions for N={n}: {count_solutions(n)}")


if __name__ == "__main__":
    main()
