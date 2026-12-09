#!/usr/bin/env python3
"""64-Maze Blitz solver: minimum 4-directional steps from 'S' to 'E'.

Modes
-----
* stdin mode (default): read a batch from stdin, print one answer per maze.
* file mode: when /input holds .in files, solve each /input/<id>.in batch
  and write its answers to /output/<id>.out.

Input format: line 1 is T (1..64). Each maze starts with "R C"
(2 <= R, C <= 120), then R rows of C characters ('.', '#', 'S', 'E').

Only the standard library is used. The search is a flat-index BFS over
the grid with collections.deque, so it runs in time linear in the number
of cells and exits as soon as the exit cell is reached.
"""

import os
import sys
from collections import deque


def solve_batch(data):
    """Solve one batch from raw input bytes; return a list of answers."""
    tokens = data.split()
    if not tokens:
        return []
    pos = 0
    total = int(tokens[pos])
    pos += 1
    answers = []
    for _ in range(total):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        # Join the R row tokens into one flat bytes object; '#' is a wall.
        grid = b"".join(tokens[pos:pos + rows])
        pos += rows
        start = grid.find(b"S")
        goal = grid.find(b"E")
        if start < 0 or goal < 0:
            answers.append(-1)
            continue
        size = rows * cols
        dist = [-1] * size
        dist[start] = 0
        queue = deque((start,))
        found = -1
        wall = 35  # ord('#')
        last_col = cols - 1
        append = queue.append
        popleft = queue.popleft
        while queue:
            cell = popleft()
            if cell == goal:
                found = dist[cell]
                break
            step = dist[cell] + 1
            if cell >= cols:
                nxt = cell - cols
                if grid[nxt] != wall and dist[nxt] < 0:
                    dist[nxt] = step
                    append(nxt)
            if cell + cols < size:
                nxt = cell + cols
                if grid[nxt] != wall and dist[nxt] < 0:
                    dist[nxt] = step
                    append(nxt)
            col = cell % cols
            if col > 0:
                nxt = cell - 1
                if grid[nxt] != wall and dist[nxt] < 0:
                    dist[nxt] = step
                    append(nxt)
            if col < last_col:
                nxt = cell + 1
                if grid[nxt] != wall and dist[nxt] < 0:
                    dist[nxt] = step
                    append(nxt)
        answers.append(found)
    return answers


def run_file_mode(input_dir, output_dir):
    """Solve every /input/<id>.in batch into /output/<id>.out."""
    os.makedirs(output_dir, exist_ok=True)
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answers = solve_batch(data)
        out_path = os.path.join(output_dir, name[:-3] + ".out")
        with open(out_path, "w") as handle:
            handle.write("\n".join(str(a) for a in answers))
            if answers:
                handle.write("\n")


def main():
    input_dir = "/input"
    if os.path.isdir(input_dir) and any(
        name.endswith(".in") for name in os.listdir(input_dir)
    ):
        run_file_mode(input_dir, "/output")
        return
    answers = solve_batch(sys.stdin.buffer.read())
    sys.stdout.write("\n".join(str(a) for a in answers))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
