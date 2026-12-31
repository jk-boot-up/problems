# 2523. Closest Prime Numbers in Range — v1: Test each number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/closest-prime-numbers-in-range/)

## Problem

Return the two primes `num1 < num2` in `[left, right]` with the smallest difference; for ties, the pair with the smallest `num1`. If there are fewer than two primes, return `[-1,-1]`.

**Example**
```
left = 10, right = 19 → [11,13]
left = 4, right = 6   → [-1,-1]
```

**Constraints**
* `1 <= left <= right <= 10^6`

## Approach: Test each number

> Divide each number of the range by all candidates up to its square root.

**Stop early.** A distance of 1 (only 2 and 3) or 2 cannot be beaten by a later pair, so the search can stop there. Such twin primes are frequent; most ranges end after a few numbers.

* Time: **O(L · √R)** — `L` numbers in the range, if no twins appear.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2523/v1/ClosestPrimes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2523/v1/ClosestPrimesTest.java` | JUnit 6 tests |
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

* [v2-sieve-of-eratosthenes](../v2-sieve-of-eratosthenes/README.md): Sieve of Eratosthenes (`O(R log log R)` time, `O(R)` space)
