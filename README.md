# Word Counter

A simple Python program that analyzes a text file and provides statistics in JSON format.

## Features
- AI-Optimized JSON output (compact and flat).
- Counts total words.
- Counts characters (with and without spaces).

## Usage
1. Place your text in `input.txt`.
2. Run the script:
   ```bash
   python3 word_counter.py
   ```

## Output Example
```json
{"statistics": {"word_count": 250, "character_count": {"with_spaces": 1662, "without_spaces": 1411}}}
```
