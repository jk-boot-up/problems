# 2115. Find All Possible Recipes from Given Supplies — v2: Topological order

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/)

## Problem

`recipes[i]` needs all of `ingredients[i]`, which may be supplies or other recipes. Supplies are unlimited. Return all recipes that can be made, in any order.

**Example**
```
recipes = ["bread","sandwich"], ingredients = [["yeast","flour"],["bread","meat"]],
supplies = ["yeast","flour","meat"] → ["bread","sandwich"]
```

**Constraints**
* up to `100` recipes, with up to `100` ingredients each; recipes may depend on each other in a circle

## Approach: Topological order

> Treat supplies as finished; every finished item brings the recipes that need it one step closer.

**Count what is missing.** Each recipe stores how many ingredients are missing, and each ingredient lists its recipes. Put the supplies into a queue. Taking an item out lowers the count of all recipes that use it; at 0 the recipe is made and joins the queue. Recipes in a circle never reach 0.

* Time: **O(R + E + S)** — recipes, all ingredient entries, and supplies.
* Space: **O(R + E + S)** — lists, counts and queue.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2115/v2/RecipesFromSupplies.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2115/v2/RecipesFromSuppliesTest.java` | JUnit 6 tests |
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

* [v1-repeat-until-nothing-changes](../v1-repeat-until-nothing-changes/README.md): Repeat until nothing changes (`O(R · E)` time, `O(R + S)` space)
