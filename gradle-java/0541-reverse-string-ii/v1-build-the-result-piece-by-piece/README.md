# 541. Reverse String II — v1: Build the result piece by piece

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-string-ii/)

## Problem

For every `2k` letters from the start, reverse the first `k`. At the end, if fewer than `k` letters are left, reverse them all.

**Example**
```
"abcdefg", k = 2 → "bacdfeg"
"abcd", k = 2    → "bacd"
```

**Constraints**
* `1 <= s.length, k <= 10^4`

## Approach: Build the result piece by piece

> Append each piece of k letters, reversed for even pieces.

**Alternate.** Cut the string into pieces of `k` letters. The pieces with an even number are appended in reverse, the others unchanged.

* Time: **O(n)** — each letter is appended once.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0541/v1/ReverseStringTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0541/v1/ReverseStringTwoTest.java` | JUnit 6 tests |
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

* [v2-reverse-in-blocks](../v2-reverse-in-blocks/README.md): Reverse in blocks (`O(n)` time, `O(n)` space)
