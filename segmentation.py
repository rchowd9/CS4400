import re
from math import log

# Example dictionary with word frequencies (can be replaced with a real corpus)
# Frequencies are arbitrary here; in practice, use a large corpus for accuracy.
WORD_FREQ = {
    "the": 5000, "longest": 300, "list": 200, "of": 4000, "stuff": 150,
    "at": 3500, "domain": 250, "name": 300, "long": 500, "last": 200,
    "com": 1000
}

# Precompute log probabilities for efficiency
TOTAL_FREQ = sum(WORD_FREQ.values())
WORD_LOG_PROB = {w: log(freq / TOTAL_FREQ) for w, freq in WORD_FREQ.items()}

def word_prob(word):
    """Return log probability of a word; unknown words get a small probability."""
    return WORD_LOG_PROB.get(word, log(1 / (TOTAL_FREQ * 1000)))

def segment_text(text):
    """
    Segment text into words using dynamic programming.
    Returns the most probable segmentation.
    """
    text = text.lower()
    n = len(text)
    # dp[i] = (best_log_prob, best_segmentation) for first i characters
    dp = [(float('-inf'), [])] * (n + 1)
    dp[0] = (0.0, [])

    for i in range(1, n + 1):
        best_prob = float('-inf')
        best_seg = None
        # Try all possible previous split points
        for j in range(max(0, i - 20), i):  # limit word length to 20 for efficiency
            word = text[j:i]
            prob = dp[j][0] + word_prob(word)
            if prob > best_prob:
                best_prob = prob
                best_seg = dp[j][1] + [word]
        dp[i] = (best_prob, best_seg)

    return dp[n][1]

if __name__ == "__main__":
    # Example input
    url = "thelongestlistofthelongeststuffatthelongestdomainnameatlonglastcom"
    words = segment_text(url)
    print("Segmented words:", words)
