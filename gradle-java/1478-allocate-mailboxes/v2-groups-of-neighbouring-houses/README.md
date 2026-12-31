# 1478. Allocate Mailboxes — v2: Groups of neighbouring houses

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/allocate-mailboxes/)

## Problem

Place `k` mailboxes along a street with the given houses. Return the smallest possible sum of the distances from each house to its nearest mailbox.

**Example**
```
[1,4,8,10,20], k = 3  → 5
[2,3,5,12,18], k = 2  → 9
```

**Constraints**
* `1 <= k <= n <= 100`

## Approach: Groups of neighbouring houses

> Each mailbox serves a group of neighbours and stands best at their median.

**Cost of a group.** Sort the houses. For the group `i … j`, the median is optimal, and the outer two houses together cost `h[j] - h[i]`, wherever the mailbox stands between them. So `cost[i][j] = cost[i+1][j-1] + h[j] - h[i]`.
**DP over groups.** `best[j]` is the smallest sum for the first `j` houses. With one more mailbox, try all beginnings `i` of the last group: `best[i] + cost[i][j-1]`.

* Time: **O(k · n²)** — plus O(n²) for the costs.
* Space: **O(n²)** — the costs.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1478/v2/AllocateMailboxes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1478/v2/AllocateMailboxesTest.java` | JUnit 6 tests |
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

* [v1-try-all-groups](../v1-try-all-groups/README.md): Try all groups (`O(n · 2^n)` time, `O(n)` space)
