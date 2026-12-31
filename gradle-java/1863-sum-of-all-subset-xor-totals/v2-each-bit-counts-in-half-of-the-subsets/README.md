# 1863. Sum of All Subset XOR Totals — v2: Each bit counts in half of the subsets

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-all-subset-xor-totals/)

## Problem

Return the sum of the XOR of all subsets of `nums`. The empty subset gives 0; equal subsets from different places count separately.

**Example**
```
[1,3]         → 6    (0 + 1 + 3 + 2)
[5,1,6]       → 28
[3,4,5,6,7,8] → 480
```

**Constraints**
* `1 <= nums.length <= 12`

## Approach: Each bit counts in half of the subsets

> If any number has a bit, exactly half of all subsets have it in their XOR.

**Pair up the subsets.** Take one number with the bit. Every subset without it has a partner with it, and exactly one of the two has the bit in its XOR. So each bit that occurs contributes its value `2^(n-1)` times. The occurring bits together are the OR of all numbers.

* Time: **O(n)** — one pass for the OR.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1863/v2/SubsetXorTotals.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1863/v2/SubsetXorTotalsTest.java` | JUnit 6 tests |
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

* [v1-take-or-leave](../v1-take-or-leave/README.md): Take or leave (`O(2^n)` time, `O(n)` space)
