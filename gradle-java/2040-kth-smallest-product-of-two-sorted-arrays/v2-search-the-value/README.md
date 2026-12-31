# 2040. Kth Smallest Product of Two Sorted Arrays — v2: Search the value

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-smallest-product-of-two-sorted-arrays/)

## Problem

Both arrays are sorted and may contain negative numbers. Return the `k`-th smallest of all products `nums1[i] * nums2[j]` (`k` starts at 1).

**Example**
```
[2,5], [3,4], k = 2                → 8
[-4,-2,0,3], [2,4], k = 6          → 0
[-2,-1,0,1,2], [-3,-1,2,4,5], k = 3 → -6
```

**Constraints**
* up to `5 * 10^4` numbers each, values from `-10^5` to `10^5`

## Approach: Search the value

> Count how many products are at most v; the smallest v with at least k of them is the answer.

**Two nested searches.** The count of products `<= v` never falls when `v` rises, so bisect over `v`. For a fixed number `a`, the products with the sorted `nums2` are sorted too: rising for `a >= 0`, falling for `a < 0`. So a second binary search finds how many of them are at most `v`.

* Time: **O(n · log m · log R)** — `R` is the range of the products, about `2 · 10^10`.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2040/v2/KthProduct.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2040/v2/KthProductTest.java` | JUnit 6 tests |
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

* [v1-sort-all-products](../v1-sort-all-products/README.md): Sort all products (`O(n · m · log(n · m))` time, `O(n · m)` space)
