# 564. Find the Closest Palindrome — v2: Five candidates

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-closest-palindrome/)

## Problem

`n` is a number as a string. Return the closest palindrome that is not `n` itself; for equal distances, the smaller one.

**Example**
```
"123" → "121"
"1"   → "0"
```

**Constraints**
* up to `18` digits, `1 <= n < 10^18`

## Approach: Five candidates

> Mirror the first half, once as it is and once raised or lowered by 1.

**Only a few can be closest.** Mirroring the first half (with the middle digit) keeps the high digits, so the result is close. If the mirror image is `n` itself or lies on the far side, the prefix plus or minus 1 is better. If the number of digits changes, the candidates are `99…9` with one digit less and `10…01` with one more. Compare the five.

* Time: **O(d)** — `d` digits, a constant number of candidates.
* Space: **O(d)** — the strings.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0564/v2/ClosestPalindrome.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0564/v2/ClosestPalindromeTest.java` | JUnit 6 tests |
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

* [v1-walk-in-both-directions](../v1-walk-in-both-directions/README.md): Walk in both directions (`O(10^(d/2) · d)` time, `O(1)` space)
