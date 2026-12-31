# 2381. Shifting Letters II — v2: Difference array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shifting-letters-ii/)

## Problem

`shifts[i] = [start, end, direction]` moves the letters from `start` to `end` (inclusive) one step forward (1) or backward (0) in the alphabet, wrapping around. Return the final string.

**Example**
```
"abc", [[0,1,0],[1,2,1],[0,2,1]] → "ace"
"dztz", [[0,0,0],[1,1,1]]        → "catz"
```

**Constraints**
* up to `5 * 10^4` letters and shifts

## Approach: Difference array

> Each range changes only two entries; a running sum gives the shift of every letter.

**Mark the borders.** Add ±1 at `start` and take it back at `end + 1`. The prefix sum up to `i` is the total shift of letter `i`; reduce it modulo 26 to a number from 0 to 25.

* Time: **O(n + q)** — `q` shifts, one pass over the string.
* Space: **O(n)** — the difference array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2381/v2/ShiftingLetters.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2381/v2/ShiftingLettersTest.java` | JUnit 6 tests |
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

* [v1-shift-letter-by-letter](../v1-shift-letter-by-letter/README.md): Shift letter by letter (`O(n · q)` time, `O(n)` space)
