import json
import os
import re
from collections import Counter

def analyze_text(file_path):
    """
    Analyzes the text file and returns statistics.
    """
    if not os.path.exists(file_path):
        return {"error": f"File '{file_path}' not found."}

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()

        # Basic statistics
        char_count_with_spaces = len(text)
        char_count_without_spaces = len(text.replace(" ", "").replace("\n", "").replace("\r", ""))
        
        # Word extraction using regex to handle punctuation
        words = re.findall(r'\b\w+\b', text.lower())
        word_count = len(words)
        
        # Sentence count (rough estimation)
        sentences = re.split(r'[.!?]+', text)
        sentence_count = len([s for s in sentences if s.strip()])

        # Word frequency
        word_freq = Counter(words)
        top_words = dict(word_freq.most_common(5))

        stats = {
            "statistics": {
                "word_count": word_count,
                "character_count": {
                    "with_spaces": char_count_with_spaces,
                    "without_spaces": char_count_without_spaces
                }
            }
        }
        return stats

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    input_file = "input.txt"
    results = analyze_text(input_file)
    
    # AI Efficient Output (Compact JSON)
    print(json.dumps(results, ensure_ascii=False))

    # Save for reference
    output_file = "stats.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
