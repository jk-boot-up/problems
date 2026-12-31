# 1526. Minimum Number of Increments on Subarrays to Form a Target Array — v2: Sum of all rises

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/)

## Problem

Starting from zeros, one operation adds 1 to every element of a chosen subarray. Return the fewest operations that produce `target`.

**Example**
```
[1,2,3,2,1] → 3
[3,1,1,2]   → 4
[3,1,5,4,2] → 7
```

**Constraints**
* `1 <= target.length <= 10^5`, values up to `10^5`

## Approach: Sum of all rises

> Operations continue from one element to the next; only a rise needs new ones.

**Count the starts.** At element `i`, `target[i]` operations are active. All that were active at `i - 1` can go on for free. If the target is higher, exactly the difference must start here; if lower, some just end.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1526/v2/MinIncrementsOnSubarrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1526/v2/MinIncrementsOnSubarraysTest.java` | JUnit 6 tests |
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

* [v1-divide-at-the-minimum](../v1-divide-at-the-minimum/README.md): Divide at the minimum (`O(n²)` time, `O(n)` space)
