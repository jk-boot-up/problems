# 2193. Minimum Number of Moves to Make Palindrome — v1: Really swap

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Fenwick Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-moves-to-make-palindrome/)

## Problem

In one move, two neighbouring characters are swapped. Return the fewest moves that turn `s` into a palindrome (always possible).

**Example**
```
"aabb"   → 2
"letelt" → 2
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters

## Approach: Really swap

> Bring the partner of the first character to the end, then shrink the text.

**Greedy with two pointers.** Search from the right for the partner of the left character and move it outwards step by step. If there is none, the character belongs in the middle: add its distance to the middle, but leave it where it is and continue with the next one.

* Time: **O(n²)** — a search and shifts for every pair.
* Space: **O(n)** — the characters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2193/v1/PalindromeMoves.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2193/v1/PalindromeMovesTest.java` | JUnit 6 tests |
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

* [v2-target-positions-and-inversions](../v2-target-positions-and-inversions/README.md): Target positions and inversions (`O(n log n)` time, `O(n)` space)
