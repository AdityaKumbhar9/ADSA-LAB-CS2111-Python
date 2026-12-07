def brute_force_match(text, pattern):
    n, m = len(text), len(pattern)
    for i in range(n - m + 1):
        if text[i:i + m] == pattern:
            print(f"Pattern '{pattern}' found at index {i}")

if __name__ == "__main__":
    text = "Patient reports mild fever and intermittent fever pattern."
    pattern = "fever"
    brute_force_match(text, pattern)
