# 3170. Lexicographically Minimum String After Removing Stars — v2: One stack per letter

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lexicographically-minimum-string-after-removing-stars/)

## Problem

Each `*` removes itself and one smallest letter to its left. Choose the letters so that the remaining string is lexicographically smallest, and return it.

**Example**
```
"aaba*" → "aab"
"abc"   → "abc"
```

**Constraints**
* `1 <= s.length <= 10^5`; all stars can be removed

## Approach: One stack per letter

> A star removes the last occurrence of the smallest letter before it.

**Rightmost copy.** If the smallest letter occurs several times, remove the last one: small letters at the front are worth more. Keep a stack of positions for each of the 26 letters; for a star, find the first non-empty stack and delete its top position.

* Time: **O(26 · n)** — up to 26 stacks are checked per star.
* Space: **O(n)** — the positions.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3170/v2/ClearStars.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3170/v2/ClearStarsTest.java` | JUnit 6 tests |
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

* [v1-search-to-the-left](../v1-search-to-the-left/README.md): Search to the left (`O(n²)` time, `O(n)` space)
