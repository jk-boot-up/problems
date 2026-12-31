# 297. Serialize and Deserialize Binary Tree — v2: Preorder with null markers

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)

## Problem

Design `serialize(TreeNode)` → `String` and `deserialize(String)` → `TreeNode` so that deserializing a serialized tree reproduces it
exactly. Any format is allowed.

**Example**
```
[1,2,3,null,null,4,5] → "1,2,#,#,3,4,#,#,5,#,#" → [1,2,3,null,null,4,5]
```

**Constraints**
* `0 <= n <= 10^4`; `-1000 <= Node.val <= 1000`

## Approach: Preorder with null markers

> Write the tree in preorder with a marker for every null child; reading it back in the same order rebuilds it uniquely.

**Preorder + `#`.** Serialize: value, then left subtree, then right subtree, with `#` for null. Deserialize: read tokens in the same order;
`#` returns null, otherwise create the node and build its left then right subtree. An explicit stack avoids deep recursion.

* Time: **O(n)** — each node is written and read once.
* Space: **O(n)** — the string and the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0297/v2/Codec.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0297/v2/CodecTest.java` | JUnit 6 tests |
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

* [v1-explicit-stack](../v1-explicit-stack/README.md): Explicit stack (`O(n)` time, `O(n)` space)
