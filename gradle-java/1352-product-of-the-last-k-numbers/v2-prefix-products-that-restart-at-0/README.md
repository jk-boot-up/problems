# 1352. Product of the Last K Numbers — v2: Prefix products that restart at 0

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/product-of-the-last-k-numbers/)

## Problem

`add(num)` appends a number to a stream. `getProduct(k)` returns the product of the last `k` numbers.

**Example**
```
add 3, 0, 2, 5, 4: getProduct(2) → 20, getProduct(3) → 40, getProduct(4) → 0
add 8:             getProduct(2) → 32
```

**Constraints**
* `0 <= num <= 100`, up to `4 * 10^4` calls, products fit in an `int`

## Approach: Prefix products that restart at 0

> A quotient of two prefix products gives any product; a zero wipes out everything before it.

**Prefix products.** Each entry is the product of all numbers since the last zero, with a 1 in front. The product of the last `k` is the last entry divided by the one `k` places earlier. A zero clears the list; if `k` reaches back to or beyond it, the product is 0.

* Time: **O(1)** — per call.
* Space: **O(n)** — the prefix products.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1352/v2/ProductOfNumbers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1352/v2/ProductOfNumbersTest.java` | JUnit 6 tests |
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

* [v1-multiply-on-demand](../v1-multiply-on-demand/README.md): Multiply on demand (`O(k)` time, `O(n)` space)
