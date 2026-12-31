# 299. Bulls and Cows — v1: Bulls first, then cows

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bulls-and-cows/)

## Problem

Given a `secret` and a `guess` of the same length (digits only), return the hint `"xAyB"`: `x` **bulls** (right digit, right position)
and `y` **cows** (digits in the guess that are in the secret but in the wrong position, each secret digit used at most once).

**Example**
```
secret = "1807", guess = "7810" → "1A3B"
secret = "1123", guess = "0111" → "1A1B"
```

**Constraints**
* `1 <= length <= 1000`

## Approach: Bulls first, then cows

> Mark the bulls, then search a free partner for each other digit.

**Two passes with marks.** A digit of the secret can be used once only. Bulls must be found first, so that no cow takes their partner.

* Time: **O(n²)** — a search per digit.
* Space: **O(n)** — the marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0299/v1/BullsAndCows.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0299/v1/BullsAndCowsTest.java` | JUnit 6 tests |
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

* [v2-one-pass-with-a-signed-tally](../v2-one-pass-with-a-signed-tally/README.md): One pass with a signed tally (`O(n)` time, `O(1)` space)
