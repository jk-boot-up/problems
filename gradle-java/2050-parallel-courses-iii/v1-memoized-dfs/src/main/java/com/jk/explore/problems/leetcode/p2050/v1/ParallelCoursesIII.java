package com.jk.explore.problems.leetcode.p2050.v1;

import java.util.ArrayList;
import java.util.List;

public class ParallelCoursesIII {

    private List<List<Integer>> needs;
    private int[] time, finish;

    public int minimumTime(int n, int[][] relations, int[] time) {
        this.time = time;
        needs = new ArrayList<>();
        for (int i = 0; i < n; i++) needs.add(new ArrayList<>());
        for (int[] r : relations) needs.get(r[1] - 1).add(r[0] - 1);
        finish = new int[n];
        int months = 0;
        for (int i = 0; i < n; i++) months = Math.max(months, finish(i));
        return months;
    }

    private int finish(int c) {
        if (finish[c] > 0) return finish[c];
        int start = 0;
        for (int p : needs.get(c)) start = Math.max(start, finish(p));
        return finish[c] = start + time[c];
    }
}
