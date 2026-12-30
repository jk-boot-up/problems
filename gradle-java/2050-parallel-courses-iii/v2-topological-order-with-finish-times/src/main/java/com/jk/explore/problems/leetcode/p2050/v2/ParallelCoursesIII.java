package com.jk.explore.problems.leetcode.p2050.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class ParallelCoursesIII {

    public int minimumTime(int n, int[][] relations, int[] time) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < n; i++) next.add(new ArrayList<>());
        int[] waiting = new int[n], start = new int[n];
        for (int[] r : relations) {
            next.get(r[0] - 1).add(r[1] - 1);
            waiting[r[1] - 1]++;
        }
        Deque<Integer> ready = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (waiting[i] == 0) ready.add(i);
        int months = 0;
        while (!ready.isEmpty()) {
            int c = ready.poll(), end = start[c] + time[c];
            months = Math.max(months, end);
            for (int d : next.get(c)) {
                start[d] = Math.max(start[d], end);
                if (--waiting[d] == 0) ready.add(d);
            }
        }
        return months;
    }
}
