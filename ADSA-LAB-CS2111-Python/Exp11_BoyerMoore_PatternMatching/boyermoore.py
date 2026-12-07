def boyer_moore(text, pattern):
    m, n = len(pattern), len(text)
    bad_char = {pattern[i]: i for i in range(m)}
    shift = 0
    while shift <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1
        if j < 0:
            print(f"Pattern '{pattern}' found at index {shift}")
            shift += m - bad_char.get(text[shift + m], -1) if shift + m < n else 1
        else:
            shift += max(1, j - bad_char.get(text[shift + j], -1))

if __name__ == "__main__":
    text = "ABACAABACCABACABAABB"
    pattern = "ABAC"
    boyer_moore(text, pattern)
