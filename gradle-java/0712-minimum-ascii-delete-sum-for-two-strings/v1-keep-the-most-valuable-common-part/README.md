# 712. Minimum ASCII Delete Sum for Two Strings — v1: Keep the most valuable common part

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-ascii-delete-sum-for-two-strings/)

## Problem

Return the lowest total ASCII value of characters deleted from `s1` and `s2` to make the two strings equal.

**Example**
```
"sea", "eat"      → 231   (delete 's' = 115 and 't' = 116)
"delete", "leet"  → 403
```

**Constraints**
* `1 <= length <= 1000`, lower-case letters

## Approach: Keep the most valuable common part

> Maximise what stays instead of minimising what goes.

**Change the question.** The letters that stay form a common subsequence. It stays in both texts, so the cost is the sum of all letters minus twice the value of this subsequence. `keep[i][j]` is its best value for the first `i` and `j` letters.

* Time: **O(m · n)** — one step per pair.
* Space: **O(m · n)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0712/v1/MinimumDeleteSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0712/v1/MinimumDeleteSumTest.java` | JUnit 6 tests |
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

* [v2-dp-over-suffixes](../v2-dp-over-suffixes/README.md): DP over suffixes (`O(mn)` time, `O(n)` space)
