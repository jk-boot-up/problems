# 997. Find the Town Judge — v1: Matrix of trust

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-town-judge/)

## Problem

In a town of `n` people, `trust[i] = [a, b]` means `a` trusts `b`. The judge trusts nobody, is trusted by everybody else, and there is
exactly one such person if any. Return the judge's label, or `-1`.

**Example**
```
n = 2, trust = [[1,2]]             → 2
n = 3, trust = [[1,3],[2,3]]       → 3
n = 3, trust = [[1,3],[2,3],[3,1]] → -1
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Matrix of trust

> Test for each person whether the row is empty and the column is full.

**Direct translation.** The judge trusts nobody, so the row contains no mark. All others trust the judge, so the column contains `n - 1` marks.

* Time: **O(n² + t)** — for `t` pairs of trust.
* Space: **O(n²)** — the matrix.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0997/v1/FindTheTownJudge.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0997/v1/FindTheTownJudgeTest.java` | JUnit 6 tests |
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

* [v2-trust-score](../v2-trust-score/README.md): Trust score (`O(n + t)` time, `O(n)` space)
