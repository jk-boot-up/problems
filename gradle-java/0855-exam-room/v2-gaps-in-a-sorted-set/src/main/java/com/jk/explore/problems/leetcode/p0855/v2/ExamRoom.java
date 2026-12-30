package com.jk.explore.problems.leetcode.p0855.v2;

import java.util.TreeSet;

public class ExamRoom {

    private final int n;
    private final TreeSet<Integer> students = new TreeSet<>();
    private final TreeSet<int[]> gaps = new TreeSet<>((x, y) -> distance(x) != distance(y) ? Integer.compare(distance(y), distance(x)) : Integer.compare(x[0], y[0]));

    public ExamRoom(int n) {
        this.n = n;
        gaps.add(new int[]{-1, n});
    }

    private int distance(int[] g) {
        if (g[0] == -1 && g[1] == n) return n;
        if (g[0] == -1) return g[1];
        if (g[1] == n) return n - 1 - g[0];
        return (g[1] - g[0]) / 2;
    }

    public int seat() {
        int[] g = gaps.pollFirst();
        int p = g[0] == -1 ? 0 : g[1] == n ? n - 1 : (g[0] + g[1]) / 2;
        gaps.add(new int[]{g[0], p});
        gaps.add(new int[]{p, g[1]});
        students.add(p);
        return p;
    }

    public void leave(int p) {
        students.remove(p);
        Integer a = students.lower(p), b = students.higher(p);
        int left = a == null ? -1 : a, right = b == null ? n : b;
        gaps.remove(new int[]{left, p});
        gaps.remove(new int[]{p, right});
        gaps.add(new int[]{left, right});
    }
}
