from pathlib import Path

ENTRY = 'Day 1 (4 min): stand, roll shoulders slowly 10x each way, gentle neck half-circles, 1 minute of slow breathing.\nDay 2 (3 min): look 6 metres away for 60 seconds, blink slowly, then 10 seated spinal twists.\nDay 3 (5 min): wall-free posture reset — stand tall, squeeze shoulder blades 10x, march in place 1 minute.\nDay 4 (4 min): wrist circles, finger spreads, forearm stretch held gently 20 seconds per side.\nDay 5 (5 min): sit-to-stand from chair 8x at easy pace, calf raises holding desk edge 10x.\nDay 6 (3 min): eye rest again plus box breathing: in 4, hold 4, out 4, hold 4, four rounds.\nDay 7 (5 min): repeat your favourite day, finish with 1 minute standing tall and breathing slowly. Stop any move that hurts.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
