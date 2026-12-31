# 313. Super Ugly Number — v1: Heap of candidates

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/super-ugly-number/)

## Problem

A **super ugly number** is a positive integer whose prime factors all appear in the array `primes`. Return the `n`-th super ugly number
(1 is the first). The answer fits in a 32-bit signed integer.

**Example**
```
n = 12, primes = [2,7,13,19] → 32
   (1,2,4,7,8,13,14,16,19,26,28,32)
n = 1,  primes = [2,3,5]     → 1
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= primes.length <= 100`, primes are distinct and sorted

## Approach: Heap of candidates

> Take the smallest number and add its products with all primes.

**Priority queue.** Every super ugly number is a smaller one times a prime. The same product can be created in several ways, so equal numbers are removed together. Most of the products are never needed. They can exceed 32 bits, so use `long`.

* Time: **O(n · k · log(n · k))** — `k` products per number, each with a heap operation.
* Space: **O(n · k)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0313/v1/SuperUglyNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0313/v1/SuperUglyNumberTest.java` | JUnit 6 tests |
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

* [v2-one-pointer-per-prime](../v2-one-pointer-per-prime/README.md): One pointer per prime (`O(n · k)` time, `O(n + k)` space)
