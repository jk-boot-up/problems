# 3234. Count the Number of Substrings With Dominant Ones — v2: Jump from zero to zero

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-substrings-with-dominant-ones/)

## Problem

A binary string has dominant ones if its number of ones is at least the square of its number of zeros. Return how many substrings have dominant ones.

**Example**
```
"00011"  → 5
"101101" → 16
```

**Constraints**
* `1 <= s.length <= 4 * 10^4`

## Approach: Jump from zero to zero

> A dominant substring has few zeros, so for each end only about √n groups of starts are possible.

**Group the starts by the number of zeros.** For a fixed end, go to the left from zero to zero. All starts between two zeros have the same number of zeros, and one more 1 for each step to the left. With `z` zeros, the longest one has `ones` ones; exactly `ones - z² + 1` of these starts are good, but not more than the group has. As soon as `z²` is larger than the length, stop.

* Time: **O(n · √n)** — at most `√n` jumps per end.
* Space: **O(n)** — the previous zero of each index.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3234/v2/DominantOnes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3234/v2/DominantOnesTest.java` | JUnit 6 tests |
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

* [v1-count-every-substring](../v1-count-every-substring/README.md): Count every substring (`O(n²)` time, `O(1)` space)
