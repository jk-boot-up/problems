# 875. Koko Eating Bananas — v2: Binary search on the answer

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/koko-eating-bananas/)

## Problem

Koko eats bananas from `piles` at `k` bananas per hour, finishing one pile before moving on (an hour with fewer than `k` left in a pile is
still a full hour). Return the minimum `k` that lets her finish within `h` hours.

**Example**
```
piles = [3,6,7,11], h = 8 → 4,   piles = [30,11,23,4,20], h = 5 → 30
```

**Constraints**
* `piles.length <= h <= 10^9`; `1 <= piles[i] <= 10^9`

## Approach: Binary search on the answer

> Binary-search the eating speed: a faster speed never needs more hours.

**Monotone predicate.** Hours needed at speed `k` is `Σ ceil(p / k)`, which only decreases as `k` grows. Binary-search the smallest `k`
in `[1, max(piles)]` with `hours <= h` (sum in a `long`).

* Time: **O(n log M)** — M is the largest pile.
* Space: **O(1)** — a few variables.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0875/v2/KokoEatingBananas.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0875/v2/KokoEatingBananasTest.java` | JUnit 6 tests |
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

* [v1-try-every-speed](../v1-try-every-speed/README.md): Try every speed (`O(n · M)` time, `O(1)` space)
