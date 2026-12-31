# 32. Longest Valid Parentheses — v2: Two passes with counters

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-valid-parentheses/)

## Problem

Given a string of `'('` and `')'`, return the length of the longest **well-formed** (valid) parentheses substring.

**Example**
```
"(()" → 2,   ")()())" → 4,   "" → 0
```

**Constraints**
* `0 <= s.length <= 3 * 10^4`

## Approach: Two passes with counters

> Count opening and closing brackets from the left, then from the right.

**Without a stack.** Going from left to right, equal counts mean a valid part. If there are more closing ones, begin again. This misses parts where opening brackets are left over, such as `(()`. The second pass from right to left, with swapped roles, finds exactly these.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0032/v2/LongestValidParentheses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0032/v2/LongestValidParenthesesTest.java` | JUnit 6 tests |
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

* [v1-index-stack-with-sentinel](../v1-index-stack-with-sentinel/README.md): Index stack with sentinel (`O(n)` time, `O(n)` space)
