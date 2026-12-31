# 3480. Maximize Subarrays After Removing One Conflicting Pair — v2: The two strongest limits

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-subarrays-after-removing-one-conflicting-pair/)

## Problem

The array contains `1 … n`. Remove exactly one of the conflicting pairs; then count the non-empty subarrays that do not contain both numbers of any remaining pair. Return the largest possible count.

**Example**
```
n = 4, [[2,3],[1,4]]       → 9
n = 5, [[1,2],[2,5],[3,5]] → 12
```

**Constraints**
* `2 <= n <= 10^5`, up to `2n` pairs

## Approach: The two strongest limits

> For each right end, only the largest left partner limits the start; removing it gives the way to the second largest.

**Gain per removed pair.** Order each pair as `a < b`. For a right end `r`, all pairs with `b <= r` matter; the start must be greater than the largest such `a`, called `first`. This gives `r - first` subarrays. If the pair with `first` is removed, the limit falls to `second`, so this pair gains `first - second` at this end. Add up the gains per left number; if two pairs share the same `a`, then `second = first` and nothing is gained.

* Time: **O(n + p)** — `p` pairs, each processed once.
* Space: **O(n + p)** — the partners by right number and the gains.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3480/v2/RemoveConflictingPair.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3480/v2/RemoveConflictingPairTest.java` | JUnit 6 tests |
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

* [v1-remove-each-pair-and-count](../v1-remove-each-pair-and-count/README.md): Remove each pair and count (`O(p · (n + p))` time, `O(n)` space)
