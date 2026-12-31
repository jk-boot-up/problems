# 2592. Maximize Greatness of an Array — v1: The largest frequency

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-greatness-of-an-array/)

## Problem

Rearrange `nums` into `perm`. The greatness is the number of indices with `perm[i] > nums[i]`. Return the largest possible greatness.

**Example**
```
[1,3,5,2,1,3,1] → 4
[1,2,3,4]       → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: The largest frequency

> Only equal values stand in the way: the answer is n minus the largest count.

**Counting argument.** In sorted order, pair each number with the one `m` places later, where `m` is the largest number of equal values. That one is always larger, which gives `n - m` pairs. More is impossible: the `m` equal numbers need `m` chains, each of which ends in one unbeaten number.

* Time: **O(n)** — one pass with a hash map.
* Space: **O(n)** — the counts.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2592/v1/MaximizeGreatness.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2592/v1/MaximizeGreatnessTest.java` | JUnit 6 tests |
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

* [v2-beat-the-smallest-open-value](../v2-beat-the-smallest-open-value/README.md): Beat the smallest open value (`O(n log n)` time, `O(1)` space)
