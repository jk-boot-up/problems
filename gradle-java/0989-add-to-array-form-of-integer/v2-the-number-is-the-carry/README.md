# 989. Add to Array-Form of Integer — v2: The number is the carry

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-to-array-form-of-integer/)

## Problem

`num` holds the digits of an integer from left to right. Return the digits of `num + k`.

**Example**
```
[1,2,0,0], k = 34 → [1,2,3,4]
[2,7,4], k = 181  → [4,5,5]
[2,1,5], k = 806  → [1,0,2,1]
```

**Constraints**
* up to `10^4` digits, `1 <= k <= 10^4`

## Approach: The number is the carry

> Add the whole number k at the last digit and carry the rest to the left.

**One variable.** `k` itself is used as the carry: add the current digit to `k`, write `k % 10` and keep `k / 10`. The loop ends when both the digits and the carry are used up. The digits come out from right to left, so reverse the list at the end.

* Time: **O(n + log k)** — one step per digit.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0989/v2/AddToArrayForm.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0989/v2/AddToArrayFormTest.java` | JUnit 6 tests |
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

* [v1-large-integers](../v1-large-integers/README.md): Large integers (`O(n²)` time, `O(n)` space)
