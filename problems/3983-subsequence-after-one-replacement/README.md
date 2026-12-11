# 3983. Subsequence After One Replacement

| Field | Value |
|---|---|
| Difficulty | Medium |
| Pattern | Strings, subsequences, greedy prefix-state DP |
| Original problem | [LeetCode](https://leetcode.com/problems/subsequence-after-one-replacement/) |
| Video | Add the published Binary Phoenix URL here |

## Approach

Decide whether you can form a subsequence of `t` with length `len(s)` that differs from `s` in at most one position.

Maintain two pointers into `s`:

- `zero` — longest prefix matched with **no** replacements
- `one` — longest prefix matched with **at most one** replacement

For every character in `t`:

1. Extend `one` on a match, or spend the single replacement from the previous `zero` state.
2. Then extend `zero` on an exact match.

Skipping a character is implicit when a pointer stays unchanged. For a given replacement budget, the longest matched prefix dominates shorter ones because less of `s` remains.

### Example

`s = "abc"`, `t = "xayc"` → `true` (choose `a,y,c`, replace `b` with `y`).

| Character | zero | one |
|---|---:|---:|
| start | 0 | 0 |
| x | 0 | 1 |
| a | 1 | 1 |
| y | 1 | 2 |
| c | 1 | 3 |

## Complexity

`O(len(t))` time and `O(1)` auxiliary space, excluding the input strings. The C++ judge signature passes strings by value.

## Implementations

- [C++](solution.cpp)
- [Python](solution.py)

## Tests

```bash
python test_solution.py
```

Runs sample cases and exhaustive small binary-alphabet checks against a brute-force oracle.

## Related

- Repository: [leetcode-solutions](../../)
- Channel: [Binary Phoenix](https://www.youtube.com/@binaryphoenix01)

If this explanation helps, consider starring the repository.
