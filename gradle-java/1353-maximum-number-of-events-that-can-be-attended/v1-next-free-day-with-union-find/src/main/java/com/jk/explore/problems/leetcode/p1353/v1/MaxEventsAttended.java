package com.jk.explore.problems.leetcode.p1353.v1;

import java.util.Arrays;
import java.util.Comparator;

public class MaxEventsAttended {

    private int[] next;

    public int maxEvents(int[][] events) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[1]));
        next = new int[e[e.length - 1][1] + 2];
        for (int d = 0; d < next.length; d++) next[d] = d;
        int attended = 0;
        for (int[] x : e) {
            int day = find(x[0]);
            if (day <= x[1]) {
                attended++;
                next[day] = day + 1;
            }
        }
        return attended;
    }

    private int find(int d) {
        while (next[d] != d) d = next[d] = next[next[d]];
        return d;
    }
}
