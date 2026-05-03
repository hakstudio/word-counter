---
name: word_counter
description: Simple and efficient tool for counting words and characters in text files.
---

# Word Counter Skill

This tool allows an AI agent to quickly determine the scale of a text document.

## How to use
Run the script using Python:
```bash
python3 word_counter.py
```

## Input
The program reads from `input.txt` in the same directory.

## Output Format
The output is a compact JSON object designed for efficient parsing:
```json
{"statistics": {"word_count": 250, "character_count": {"with_spaces": 1662, "without_spaces": 1411}}}
```

### Fields
- `word_count`: Total number of words using word-boundary detection.
- `character_count.with_spaces`: Total length of the string.
- `character_count.without_spaces`: Total length excluding spaces and newlines.
