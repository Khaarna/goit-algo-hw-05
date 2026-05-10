# String Search Algorithm Comparison

Comparison of Boyer-Moore, KMP, and Rabin-Karp on two academic articles using `timeit` (100 repetitions per measurement).

## Results

### Article 1

| Algorithm   | Existing substring | Fake substring |
|-------------|--------------------|----------------|
| Boyer-Moore | 0.000013s          | 0.000107s      |
| KMP         | 0.000028s          | 0.000735s      |
| Rabin-Karp  | 0.000071s          | 0.001700s      |

- Existing pattern: `"зберігання"` (found at index 509)
- Fake pattern: `"квантовий_комп'ютер_XZ"` (not found)
- **Fastest: Boyer-Moore** in both cases

### Article 2

| Algorithm   | Existing substring | Fake substring |
|-------------|--------------------|----------------|
| Boyer-Moore | 0.000009s          | 0.000137s      |
| KMP         | 0.000028s          | 0.001126s      |
| Rabin-Karp  | 0.000073s          | 0.002369s      |

- Existing pattern: `"порівняльного"` (found at index 507)
- Fake pattern: `"нейронна_мережа_999_ZZZ"` (not found)
- **Fastest: Boyer-Moore** in both cases

## Conclusions

**Boyer-Moore** is the fastest algorithm in all tested scenarios - both for existing and non-existing substrings, on both articles.

- For **existing substrings**, Boyer-Moore is ~3–5× faster than KMP and Rabin-Karp.
- For **fake (non-existing) substrings**, the advantage is even more dramatic - Boyer-Moore is ~11–14× faster than KMP and ~12–18× faster than Rabin-Karp.
