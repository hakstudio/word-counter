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
            "file_name": os.path.basename(file_path),
            "statistics": {
                "word_count": word_count,
                "character_count": {
                    "with_spaces": char_count_with_spaces,
                    "without_spaces": char_count_without_spaces
                },
                "sentence_count": sentence_count,
                "top_5_frequent_words": top_words
            }
        }
        return stats

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    input_file = "input.txt"
    results = analyze_text(input_file)
    
    # Print results as formatted JSON
    print(json.dumps(results, indent=4, ensure_ascii=False))

    # Also save to a json file
    output_file = "stats.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    
    print(f"\nStatistics saved to {output_file}")
