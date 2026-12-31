# 2327. Number of People Aware of a Secret — v2: Running number of sharers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-people-aware-of-a-secret/)

## Problem

One person learns a secret on day 1. Everybody who learned it shares it with one new person per day, starting `delay` days later, and forgets it after `forget` days (no sharing on that day). Return how many know it at the end of day `n`, modulo `10^9 + 7`.

**Example**
```
n = 6, delay = 2, forget = 4 → 5
n = 4, delay = 1, forget = 3 → 6
```

**Constraints**
* `2 <= n <= 1000`, `1 <= delay < forget <= n`

## Approach: Running number of sharers

> Count who learns the secret each day; the number of sharers changes by two values per day.

**Group by day.** `fresh[d]` is the number of people who learn it on day `d`; it equals the number of sharers on that day. From one day to the next, the group from `delay` days ago begins to share and the group from `forget` days ago stops. In the end, the last `forget` groups still know it.

* Time: **O(n)** — constant work per day.
* Space: **O(n)** — one number per day.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2327/v2/PeopleAwareOfSecret.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2327/v2/PeopleAwareOfSecretTest.java` | JUnit 6 tests |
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

* [v1-distribute-into-the-future](../v1-distribute-into-the-future/README.md): Distribute into the future (`O(n · (forget - delay))` time, `O(n)` space)
