# Word Counter

A simple Python program that analyzes a text file and provides statistics in JSON format.

## Features
- Counts total words.
- Counts characters (with and without spaces).
- Estimates sentence count.
- Identifies the top 5 most frequent words.
- Outputs results to console and `stats.json`.

## Usage
1. Place your text in `input.txt`.
2. Run the script:
   ```bash
   python3 word_counter.py
   ```

## Output Example
```json
{
    "file_name": "input.txt",
    "statistics": {
        "word_count": 30,
        "character_count": {
            "with_spaces": 200,
            "without_spaces": 165
        },
        "sentence_count": 4,
        "top_5_frequent_words": {
            "python": 3,
            "is": 2,
            "used": 2,
            "and": 1,
            "more": 1
        }
    }
}
```
