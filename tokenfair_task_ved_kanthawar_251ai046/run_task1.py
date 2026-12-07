"""Execute all code cells in task1.ipynb sequentially from the repository root."""

import json
import os


def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(repo_dir)
    with open("task1.ipynb", encoding="utf-8") as f:
        nb = json.load(f)

    env = {}
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            src = "".join(cell.get("source", []))
            exec(compile(src, f"task1.ipynb#cell-{idx}", "exec"), env)

    print("Completed task1.ipynb top-to-bottom run.")


if __name__ == "__main__":
    main()
