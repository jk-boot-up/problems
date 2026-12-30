package com.jk.explore.problems.leetcode.p2013.v1;

import java.util.ArrayList;
import java.util.List;

public class DetectSquares {

    private final List<int[]> points = new ArrayList<>();
    private final MyHashMap<Integer, Integer> at = new MyHashMap<>();

    public DetectSquares() {
    }

    public void add(int[] point) {
        points.add(point.clone());
        at.merge(1001 * point[0] + point[1], 1, Integer::sum);
    }

    public int count(int[] point) {
        int total = 0;
        for (int[] p : points) {
            if (p[0] == point[0] || Math.abs(p[0] - point[0]) != Math.abs(p[1] - point[1])) continue;
            total += at.getOrDefault(1001 * p[0] + point[1], 0) * at.getOrDefault(1001 * point[0] + p[1], 0);
        }
        return total;
    }
}
