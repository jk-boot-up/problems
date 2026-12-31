# 796. Rotate String — v1: Try every shift

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotate-string/)

## Problem

A shift moves the first character of `s` to its end. Return `true` if `s` can become `goal` after some number of shifts.

**Example**
```
s = "abcde", goal = "cdeab" → true
s = "abcde", goal = "abced" → false
```

**Constraints**
* `1 <= s.length, goal.length <= 100`

## Approach: Try every shift

> Compare goal with s starting at every possible offset.

**Compare with an offset.** For each shift `k`, check that `s[(k + i) % n] == goal[i]` for all `i`.

* Time: **O(n²)** — `n` shifts, up to `n` comparisons each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0796/v1/RotateString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0796/v1/RotateStringTest.java` | JUnit 6 tests |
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

* [v2-kmp-in-the-doubled-string](../v2-kmp-in-the-doubled-string/README.md): KMP in the doubled string (`O(n)` time, `O(n)` space)
