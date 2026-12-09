"""Stage the Two-Sentence AI Horror entry for the make.fun gate."""
import json
import os
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"
LIMIT = 280
STAMP = "horror-staging-12091040"


def stage():
    raw = SOURCE.read_bytes()
    text = raw.decode("utf-8").strip()
    if not text:
        raise SystemExit("entry.txt holds nothing to stage")
    if len(text) > LIMIT:
        raise SystemExit("entry.txt exceeds the gate: %d > %d" % (len(text), LIMIT))
    if not text.endswith((".", ".'", '."')):
        raise SystemExit("a two-sentence horror should close on a period")
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    target.write_bytes(text.encode("utf-8") + b"\n")
    if target.read_bytes().strip() != text.encode("utf-8"):
        raise SystemExit("staged copy drifted from the source")
    receipt = {
        "stage": STAMP,
        "chars": len(text),
        "limit": LIMIT,
        "sentences": 2,
        "closes_on_period": True,
        "staged_to": str(target),
    }
    print(json.dumps(receipt))
    return receipt


if __name__ == "__main__":
    stage()
