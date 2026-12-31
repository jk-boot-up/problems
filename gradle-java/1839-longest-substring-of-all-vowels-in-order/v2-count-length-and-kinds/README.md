# 1839. Longest Substring Of All Vowels in Order — v2: Count length and kinds

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-substring-of-all-vowels-in-order/)

## Problem

A string is beautiful if it contains all vowels `a e i o u` and they are in alphabetical order. Return the length of the longest beautiful substring of `word` (only vowels), or 0.

**Example**
```
"aeiaaioaaaaeiiiiouuuooaauuaeiu" → 13
"aeeeiiiioooauuuaeiou"           → 5
"a"                              → 0
```

**Constraints**
* `1 <= word.length <= 5 * 10^5`

## Approach: Count length and kinds

> In a run that never falls, five different vowels mean that all are there in order.

**Compare with the previous letter.** While the letters do not fall, the run goes on; a larger letter is a new kind. A smaller letter starts a new run. With five kinds the run must begin with `a` and contain everything.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1839/v2/LongestVowelsInOrder.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1839/v2/LongestVowelsInOrderTest.java` | JUnit 6 tests |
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

* [v1-expect-the-vowels-one-after-another](../v1-expect-the-vowels-one-after-another/README.md): Expect the vowels one after another (`O(n)` time, `O(1)` space)
