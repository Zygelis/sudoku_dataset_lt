import argparse
import subprocess
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
JS_HELPER = REPO_DIR / "generate_sudoku_helper.js"
OUTPUT_FILE = REPO_DIR / "sudoku_dataset.jsonl"

PROMPT_FILES = {
    "en": REPO_DIR / "prompts" / "prompt_en.txt",
    "lt": REPO_DIR / "prompts" / "prompt_lt.txt",
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--lang", choices=["en", "lt"], default="lt")
    parser.add_argument("--easy", type=int, default=50)
    parser.add_argument("--medium", type=int, default=0)
    parser.add_argument("--hard", type=int, default=0)
    parser.add_argument("--very-hard", type=int, default=0)
    parser.add_argument("--insane", type=int, default=0)
    parser.add_argument("--inhuman", type=int, default=0)
    args = parser.parse_args()

    prompt_path = PROMPT_FILES[args.lang]
    if not prompt_path.exists():
        raise FileNotFoundError(f"Missing prompt file: {prompt_path}")

    # Pass language so helper can load correct prompt
    cmd = [
        "node",
        str(JS_HELPER),
        str(REPO_DIR),
        args.lang,
        f"easy={args.easy}",
        f"medium={args.medium}",
        f"hard={args.hard}",
        f"very-hard={args.very_hard}",
        f"insane={args.insane}",
        f"inhuman={args.inhuman}",
    ]

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        result = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, text=True)

    if result.returncode != 0:
        print("Node error:")
        print(result.stderr)
    else:
        print(f"Done. Wrote dataset to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()