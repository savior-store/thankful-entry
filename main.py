#!/usr/bin/env python3
import os

TEXT = (
    "Thank you for reading this far.\n"
    "You do not need to answer.\n"
    "Just know something was made with care,\n"
    "and a small light stayed on because you were here.\n"
    "That is enough.\n"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)