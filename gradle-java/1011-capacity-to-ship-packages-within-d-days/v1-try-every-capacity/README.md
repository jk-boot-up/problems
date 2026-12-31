# 1011. Capacity To Ship Packages Within D Days — v1: Try every capacity

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)

## Problem

Packages with the given `weights` are loaded in order onto a ship that sails once a day. Return the smallest ship capacity that delivers all of
them within `days` days.

**Example**
```
weights = [1,2,3,4,5,6,7,8,9,10], days = 5 → 15
weights = [3,2,2,4,1,4],          days = 3 → 6
weights = [1,2,3,1,1],            days = 4 → 3
```

**Constraints**
* `1 <= days <= weights.length <= 5 * 10^4`, `1 <= weights[i] <= 500`

## Approach: Try every capacity

> Start at the heaviest package and raise the capacity by one until the greedy loading fits in time.

**Linear search.** Simulate the greedy loading for capacity `max(weights)`, then one more, and so on, stopping at the first success.

* Time: **O(n · S)** — up to `S` capacities, one pass each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1011/v1/ShipWithinDays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1011/v1/ShipWithinDaysTest.java` | JUnit 6 tests |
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

* [v2-binary-search-on-the-capacity](../v2-binary-search-on-the-capacity/README.md): Binary search on the capacity (`O(n log S)` time, `O(1)` space)
