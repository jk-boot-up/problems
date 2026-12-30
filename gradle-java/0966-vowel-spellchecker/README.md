# 966. Vowel Spellchecker

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/vowel-spellchecker/)

## Problem

For each query, return the first rule that applies: the exact word; the first word in the list that is equal apart from upper and lower case; the first word that is equal if, in addition, any vowel may be replaced by any other vowel; otherwise `""`.

**Example**
```
wordlist = ["KiTe","kite","hare","Hare"]
queries: "kite" → "kite", "Kite" → "KiTe", "HARE" → "hare", "Hear" → "", "keti" → "KiTe", "keet" → ""
```

**Constraints**
* up to `5000` words and queries of up to `7` letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-every-word](v1-compare-with-every-word/README.md) | Compare with every word | `O(w · q)` | `O(1)` | [▶ animation](v1-compare-with-every-word/animation/index.html) |
| [v2-three-lookups](v2-three-lookups/README.md) | Three lookups | `O(w + q)` | `O(w)` | [▶ animation](v2-three-lookups/animation/index.html) |
