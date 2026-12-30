# 2115. Find All Possible Recipes from Given Supplies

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

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-repeat-until-nothing-changes](v1-repeat-until-nothing-changes/README.md) | Repeat until nothing changes | `O(R · E)` | `O(R + S)` | [▶ animation](v1-repeat-until-nothing-changes/animation/index.html) |
| [v2-topological-order](v2-topological-order/README.md) | Topological order | `O(R + E + S)` | `O(R + E + S)` | [▶ animation](v2-topological-order/animation/index.html) |
