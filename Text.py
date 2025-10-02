from collections import defaultdict
import re
import sys

# Basic Text Analysis Utility 

def analyze_text(text):
    # Analyse text for Word Frequency, length groups and leter frequency 
    words = re.findall(r'\b\w+\b',text.lower())

    # Calculate Word Frequency
    word_frequency = defaultdict(int)
    for word in words:
        word_frequency[word] += 1

    # Group words by length
    word_length = defaultdict(list)
    for word in text:
        word_length[len(word)].append(word)

    # Calculate letter frequency over the text 
    letter_frequency = defaultdict(int)
    for word in text:
        for letter in word:
            if letter.isalpha():
                letter_frequency[letter] += 1

    return {
        "total_words":len(words),
        "unique_words":len(set(words)),
        "word_frequency":dict(word_frequency),
        "word_length":dict(word_length),
        "letter_frequency":dict(letter_frequency)
    }

def main():
    #test_text = "The quick brown fox jumped over the lazy dog"
    test_text = sys.argv[1]
    analysis = analyze_text(test_text)
    print("Letter Frequency: ",dict(sorted(analysis["letter_frequency"].items(), key = lambda x:x[1],reverse=True)[:5]))
    print("Unique Words: ",analysis["unique_words"])
    print("Frequency by word: ",analysis["word_frequency"])


if __name__ == '__main__':
    main()


