# 572. Subtree of Another Tree — v2: Search in the text of the tree

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subtree-of-another-tree/)

## Problem

Return `true` if `subRoot` appears in `root` as a **subtree**: some node of `root` together with all its descendants is identical to
`subRoot`.

**Example**
```
root = [3,4,5,1,2], subRoot = [4,1,2]                       → true
root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2] → false
```

**Constraints**
* `1 <= n <= 2000`; `1 <= m <= 1000`

## Approach: Search in the text of the tree

> Write both trees as texts and search one inside the other.

**Serialization.** In preorder with markers for empty places, every subtree is a contiguous part of the text. A comma before each value prevents that `2` is found inside `12`. The library search is fast in practice; with a linear method such as KMP, the worst case would be O(n + m).

* Time: **O(n · m)** — worst case of the library search; the texts take O(n + m).
* Space: **O(n + m)** — both texts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0572/v2/SubtreeOfAnotherTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0572/v2/SubtreeOfAnotherTreeTest.java` | JUnit 6 tests |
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

* [v1-same-tree-check-at-every-node](../v1-same-tree-check-at-every-node/README.md): Same-tree check at every node (`O(n·m)` time, `O(h)` space)
