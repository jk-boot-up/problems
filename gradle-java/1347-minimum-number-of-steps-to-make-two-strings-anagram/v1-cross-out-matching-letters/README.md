# 1347. Minimum Number of Steps to Make Two Strings Anagram — v1: Cross out matching letters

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

## Approach: Cross out matching letters

> For each letter of s, find and remove one copy in t; what is left must be replaced.

**Pair up.** Search every letter of `s` in what remains of `t` and delete it there. Letters without a partner need a step.

* Time: **O(n²)** — a search and deletion per letter.
* Space: **O(n)** — a copy of `t`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1347/v1/MinStepsAnagram.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1347/v1/MinStepsAnagramTest.java` | JUnit 6 tests |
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

* [v2-count-the-surplus](../v2-count-the-surplus/README.md): Count the surplus (`O(n)` time, `O(1)` space)
