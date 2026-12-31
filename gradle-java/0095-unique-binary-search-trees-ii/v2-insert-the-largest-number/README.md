# 95. Unique Binary Search Trees II — v2: Insert the largest number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-binary-search-trees-ii/)

## Problem

Return all structurally unique BSTs that store exactly the values `1..n`, in any order.

**Example**
```
n = 3 → 5 trees: [1,null,2,null,3], [1,null,3,2], [2,1,3], [3,1,null,null,2], [3,2,null,1]
```

**Constraints**
* `1 <= n <= 8`

## Approach: Insert the largest number

> Create the trees for n from those for n - 1.

**Bottom-up.** The largest number can only be the root or lie on the way that always goes to the right. At each place of this way, it replaces the old subtree, which becomes its left child. Only the nodes above the new one are copied; all other parts are shared by several trees.

* Time: **O(n · Cₙ)** — `Cₙ` trees (Catalan number), each with up to `n` copied nodes.
* Space: **O(n · Cₙ)** — the trees.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0095/v2/UniqueBSTsII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0095/v2/UniqueBSTsIITest.java` | JUnit 6 tests |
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

* [v1-recursive-generation](../v1-recursive-generation/README.md): Recursive generation (`O(n · Cₙ)` time, `O(n · Cₙ)` space)
