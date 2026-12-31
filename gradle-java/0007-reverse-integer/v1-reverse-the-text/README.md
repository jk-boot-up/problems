# 7. Reverse Integer — v1: Reverse the text

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-integer/)

## Problem

Reverse the digits of a signed 32-bit integer `x`. If the result overflows the 32-bit range, return 0. Assume no 64-bit integers are
available.

**Example**
```
123 → 321,   -123 → -321,   120 → 21,   1534236469 → 0
```

**Constraints**
* `-2^31 <= x <= 2^31 - 1`

## Approach: Reverse the text

> Turn the digits around as text and check the range with a larger type.

**Conversion.** Take the absolute value as a `long`, since `-2147483648` has no positive counterpart in `int`. Reverse its text, parse it, and restore the sign. This breaks the rule of the original problem that no 64-bit numbers may be used, but it is easy to understand.

* Time: **O(log x)** — one step per digit.
* Space: **O(log x)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0007/v1/ReverseInteger.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0007/v1/ReverseIntegerTest.java` | JUnit 6 tests |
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

* [v2-digit-popping-with-overflow-check](../v2-digit-popping-with-overflow-check/README.md): Digit popping with overflow check (`O(log x)` time, `O(1)` space)
