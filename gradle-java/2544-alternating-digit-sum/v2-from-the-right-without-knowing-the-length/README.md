# 2544. Alternating Digit Sum — v2: From the right, without knowing the length

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alternating-digit-sum/)

## Problem

The first (most significant) digit of `n` is positive, and the signs of the following digits alternate. Return the sum of all digits with their signs.

**Example**
```
521    → 4   (5 − 2 + 1)
111    → 1
886996 → 0
```

**Constraints**
* `1 <= n <= 10^9`

## Approach: From the right, without knowing the length

> Subtracting the old sum from each new digit makes the signs fit automatically.

**Turn around each time.** Read the digits from right to left and set `sum = digit - sum`. This changes the sign of all digits read so far. The digit read last, the first one of the number, is positive, as required.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2544/v2/AlternatingDigits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2544/v2/AlternatingDigitsTest.java` | JUnit 6 tests |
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

* [v1-read-the-text-from-the-left](../v1-read-the-text-from-the-left/README.md): Read the text from the left (`O(log n)` time, `O(log n)` space)
