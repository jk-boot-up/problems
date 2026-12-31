# 1248. Count Number of Nice Subarrays — v3: Window with a count of starts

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

## Approach: Window with a count of starts

> Whenever the window holds k odd numbers, the even numbers before its first odd one give the number of possible starts.

**Remember the starts.** When the `k`-th odd number enters, move the left end past the first odd one, counting the steps: these are all valid starts. Until the next odd number arrives, every further end has the same number of starts.

* Time: **O(n)** — both ends move right only.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1248/v3/NiceSubarrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1248/v3/NiceSubarraysTest.java` | JUnit 6 tests |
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
* [v2-prefix-counts-of-odd-numbers](../v2-prefix-counts-of-odd-numbers/README.md): Prefix counts of odd numbers (`O(n)` time, `O(n)` space)
