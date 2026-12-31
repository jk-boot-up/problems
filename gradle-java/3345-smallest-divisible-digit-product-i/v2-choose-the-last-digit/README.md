# 3345. Smallest Divisible Digit Product I — v2: Choose the last digit

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-divisible-digit-product-i/)

## Problem

Return the smallest number `>= n` whose product of digits is divisible by `t`.

**Example**
```
n = 10, t = 2 → 10
n = 15, t = 3 → 16
```

**Constraints**
* `1 <= n <= 100`, `1 <= t <= 10`

## Approach: Choose the last digit

> Keep the leading digits and search a fitting last digit; the next multiple of ten always works.

**At most ten candidates.** Let `front` be the product of all digits except the last. Try the last digits from the current one up to 9. If none fits, the next number ends with 0, its product is 0, and 0 is divisible by everything.

* Time: **O(1)** — the product once, then up to ten tests.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3345/v2/DivisibleDigitProduct.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3345/v2/DivisibleDigitProductTest.java` | JUnit 6 tests |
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

* [v1-count-up](../v1-count-up/README.md): Count up (`O(1)` time, `O(1)` space)
