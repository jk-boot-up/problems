# 940. Distinct Subsequences II — v2: Count by last letter

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distinct-subsequences-ii/)

## Problem

Return the number of different non-empty subsequences of `s`, modulo `10^9 + 7`.

**Example**
```
"abc" → 7
"aba" → 6   (a, b, ab, ba, aa, aba)
"aaa" → 3
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters

## Approach: Count by last letter

> All subsequences that end with a letter are replaced when this letter appears again.

**Endings.** `ends[c]` is the number of different subsequences that end with `c`. For a new letter `c`, append it to every subsequence so far and to the empty one: `total + 1` strings. Every old string ending with `c` is among them, so this value replaces the old one instead of being added.

* Time: **O(n)** — constant work per letter.
* Space: **O(1)** — 26 values and the total.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0940/v2/DistinctSubsequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0940/v2/DistinctSubsequencesTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-collect-them-in-a-set](../v1-collect-them-in-a-set/README.md): Collect them in a set (`O(n · 2^n)` time, `O(n · 2^n)` space)
