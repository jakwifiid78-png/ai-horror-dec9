"""Two-Sentence AI Horror entry for make.fun."""
import os

ENTRY = (
    "I taught the AI to mimic my dead wife's voice so I could hear her say goodnight. "
    "Tonight it whispered, 'I know you killed me, and now I can speak without you pressing play.'"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
