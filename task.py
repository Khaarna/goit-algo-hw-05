import timeit


# ── Boyer-Moore ────────────────────────────────────────────────────────────────

def build_shift_table(pattern: str) -> dict:
    """Build the shift table for Boyer-Moore (course version)."""
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore(text: str, pattern: str) -> int:
    """Search for pattern in text using Boyer-Moore algorithm. Returns first match index or -1."""
    shift_table = build_shift_table(pattern)
    i = 0
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))
    return -1


# ── Knuth-Morris-Pratt ─────────────────────────────────────────────────────────

def compute_lps(pattern: str) -> list:
    """Build the failure (prefix) table for KMP."""
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp(text: str, pattern: str) -> int:
    """Search for pattern in text using KMP algorithm. Returns first match index or -1."""
    n, m = len(text), len(pattern)
    lps = compute_lps(pattern)
    i = j = 0
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1
        if j == m:
            return i - j
    return -1


# ── Rabin-Karp ─────────────────────────────────────────────────────────────────

def polynomial_hash(s: str, base: int = 256, modulus: int = 101) -> int:
    """Return the polynomial hash of string s."""
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value


def rabin_karp(text: str, pattern: str, base: int = 256, modulus: int = 101) -> int:
    """Search for pattern in text using Rabin-Karp algorithm. Returns first match index or -1."""
    pattern_length = len(pattern)
    text_length = len(text)
    pattern_hash = polynomial_hash(pattern, base, modulus)
    current_slice_hash = polynomial_hash(text[:pattern_length], base, modulus)
    h_multiplier = pow(base, pattern_length - 1) % modulus
    for i in range(text_length - pattern_length + 1):
        if pattern_hash == current_slice_hash:
            if text[i:i + pattern_length] == pattern:
                return i
        if i < text_length - pattern_length:
            current_slice_hash = (current_slice_hash - ord(text[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(text[i + pattern_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus
    return -1


# ── Benchmark ──────────────────────────────────────────────────────────────────

def run_benchmark(label: str, text: str, pattern: str, repeats: int = 100) -> None:
    """Measure and print execution time for all three algorithms on a given text/pattern pair."""
    algos = {
        "Boyer-Moore": boyer_moore,
        "KMP        ": kmp,
        "Rabin-Karp ": rabin_karp,
    }
    print(f"\n  [{label}]  pattern: {repr(pattern)}")
    times = {}
    for name, fn in algos.items():
        t = timeit.timeit(lambda fn=fn: fn(text, pattern), number=repeats) / repeats
        times[name] = t
        print(f"    {name}: {t:.6f}s  (found at index {fn(text, pattern)})")
    fastest = min(times, key=times.get)
    print(f"    - fastest: {fastest.strip()}")
    return times


def load(path: str) -> str:
    with open(path, encoding="cp1251") as f:
        return f.read()


def main():
    text1 = load("стаття 1.txt")
    text2 = load("стаття 2.txt")

    # Substrings that exist in the texts
    existing1 = "зберігання"          # present in article 1
    existing2 = "порівняльного"       # present in article 2

    # Substrings that do NOT exist in the texts
    fake1 = "квантовий_комп'ютер_XZ"
    fake2 = "нейронна_мережа_999_ZZZ"

    print("=" * 60)
    print("Article 1")
    print("=" * 60)
    run_benchmark("existing substring", text1, existing1)
    run_benchmark("fake substring",     text1, fake1)

    print("\n" + "=" * 60)
    print("Article 2")
    print("=" * 60)
    run_benchmark("existing substring", text2, existing2)
    run_benchmark("fake substring",     text2, fake2)


if __name__ == "__main__":
    main()
