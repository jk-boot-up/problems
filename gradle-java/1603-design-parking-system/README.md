# 1603. Design Parking System

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-parking-system/)

## Problem

A parking lot has `big`, `medium` and `small` places. `addCar(type)` (1 big, 2 medium, 3 small) parks a car in a place of its own size and returns true, or returns false if none is free.

**Example**
```
ParkingSystem(1, 1, 0): addCar(1) → true, addCar(2) → true, addCar(3) → false, addCar(1) → false
```

**Constraints**
* `0 <= places <= 1000`, up to `1000` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-keep-the-parked-cars](v1-keep-the-parked-cars/README.md) | Keep the parked cars | `O(n)` | `O(n)` | [▶ animation](v1-keep-the-parked-cars/animation/index.html) |
| [v2-one-counter-per-size](v2-one-counter-per-size/README.md) | One counter per size | `O(1)` | `O(1)` | [▶ animation](v2-one-counter-per-size/animation/index.html) |
