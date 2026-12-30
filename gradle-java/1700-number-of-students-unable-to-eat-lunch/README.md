# 1700. Number of Students Unable to Eat Lunch

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-students-unable-to-eat-lunch/)

## Problem

Students in a queue each prefer circular (`0`) or square (`1`) sandwiches; sandwiches are in a stack (`sandwiches[0]` on top). The front
student takes the top sandwich if they like it, otherwise goes to the back of the queue. This stops when nobody in the queue wants the top
sandwich. Return how many students cannot eat.

**Example**
```
students = [1,1,0,0],     sandwiches = [0,1,0,1]     → 0
students = [1,1,1,0,0,1], sandwiches = [1,0,0,0,1,1] → 3
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-simulate-the-queue](v1-simulate-the-queue/README.md) | Simulate the queue | `O(n²)` | `O(n)` | [▶ animation](v1-simulate-the-queue/animation/index.html) |
| [v2-count-preferences](v2-count-preferences/README.md) | Count preferences | `O(n)` | `O(1)` | [▶ animation](v2-count-preferences/animation/index.html) |
