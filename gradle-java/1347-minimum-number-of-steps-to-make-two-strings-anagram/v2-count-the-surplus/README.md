# 1347. Minimum Number of Steps to Make Two Strings Anagram — v2: Count the surplus

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram/)

## Problem

In one step you may replace any character of `t`. `s` and `t` have the same length. Return the minimum number of steps to make `t` an anagram of `s`.

**Example**
```
s = "bab", t = "aba"            → 1
s = "leetcode", t = "practice"  → 5
s = "anagram", t = "mangaar"    → 0
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`, lowercase letters

## Approach: Count the surplus

> Every letter that s has more often than t must be written once per missing copy.

**Difference of counts.** Count up for `s` and down for `t`. A positive value means so many copies are missing in `t`. Each step fixes exactly one missing letter by replacing one that is in surplus, so the sum of positive values is the answer.

* Time: **O(n)** — two scans.
* Space: **O(1)** — 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1347/v2/MinStepsAnagram.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1347/v2/MinStepsAnagramTest.java` | JUnit 6 tests |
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

* [v1-cross-out-matching-letters](../v1-cross-out-matching-letters/README.md): Cross out matching letters (`O(n²)` time, `O(n)` space)
