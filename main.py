import os

TEXT = """StandIn sends a trained lookalike to your desk for the first hour, so you are never late on camera. Book by 8 a.m. and your double nods through standup, sips your coffee, and logs off when you slip in.
- Lookalike matched to your badge photo
- Standup nodding and small-talk scripts included
- Seamless swap when the real you arrives
Download StandIn and let someone else be punctual for you."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
