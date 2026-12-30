package com.jk.explore.problems.leetcode.p0874.v1;

import java.util.TreeSet;

public class WalkingRobot {

    public int robotSim(int[] commands, int[][] obstacles) {
        MyHashMap<Integer, TreeSet<Integer>> columns = new MyHashMap<>(), rows = new MyHashMap<>();
        for (int[] o : obstacles) {
            columns.computeIfAbsent(o[0], k -> new TreeSet<>()).add(o[1]);
            rows.computeIfAbsent(o[1], k -> new TreeSet<>()).add(o[0]);
        }
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c < 0) {
                d = (d + (c == -1 ? 1 : 3)) % 4;
                continue;
            }
            if (d % 2 == 0) y = walk(columns.get(x), y, d == 0 ? c : -c);
            else x = walk(rows.get(y), x, d == 1 ? c : -c);
            best = Math.max(best, x * x + y * y);
        }
        return best;
    }

    private int walk(TreeSet<Integer> line, int from, int by) {
        if (line == null) return from + by;
        Integer block = by > 0 ? line.higher(from) : line.lower(from);
        if (block == null) return from + by;
        return by > 0 ? Math.min(from + by, block - 1) : Math.max(from + by, block + 1);
    }
}
