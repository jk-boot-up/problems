# 1248. Count Number of Nice Subarrays — v2: Prefix counts of odd numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-number-of-nice-subarrays/)

## Problem

Return the number of contiguous subarrays with exactly `k` odd numbers.

**Example**
```
[1,1,2,1,1], k = 3           → 2
[2,4,6], k = 1               → 0
[2,2,2,1,2,2,1,2,2,2], k = 2 → 16
```

**Constraints**
* `1 <= nums.length <= 50000`, `1 <= k <= nums.length`

## Approach: Prefix counts of odd numbers

> Two prefixes whose odd counts differ by k enclose a nice subarray.

**Prefix sum.** `seen[c]` is how many prefixes contain `c` odd numbers. For a prefix with `odd` of them, every earlier prefix with `odd - k` gives one subarray.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the counts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1248/v2/NiceSubarrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1248/v2/NiceSubarraysTest.java` | JUnit 6 tests |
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

* [v1-extend-every-start](../v1-extend-every-start/README.md): Extend every start (`O(n²)` time, `O(1)` space)
* [v3-window-with-a-count-of-starts](../v3-window-with-a-count-of-starts/README.md): Window with a count of starts (`O(n)` time, `O(1)` space)
