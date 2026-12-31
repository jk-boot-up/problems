# 1839. Longest Substring Of All Vowels in Order — v1: Expect the vowels one after another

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

## Approach: Expect the vowels one after another

> From each a, read as many of every vowel as possible in the fixed order.

**Five loops.** At an `a`, skip all `a`, then all `e`, and so on. If every vowel occurred at least once, the length counts. Continue where the reading stopped, since nothing before it can start a longer one.

* Time: **O(n)** — the reader never goes back.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1839/v1/LongestVowelsInOrder.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1839/v1/LongestVowelsInOrderTest.java` | JUnit 6 tests |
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

* [v2-count-length-and-kinds](../v2-count-length-and-kinds/README.md): Count length and kinds (`O(n)` time, `O(1)` space)
