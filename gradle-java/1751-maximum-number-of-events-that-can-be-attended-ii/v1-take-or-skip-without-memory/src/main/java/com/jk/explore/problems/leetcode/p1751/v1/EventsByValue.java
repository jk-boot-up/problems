package com.jk.explore.problems.leetcode.p1751.v1;

import java.util.Arrays;
import java.util.Comparator;

public class EventsByValue {

    public int maxValue(int[][] events, int k) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[0]));
        return best(e, 0, 0, k);
    }

    private int best(int[][] e, int i, int busyUntil, int k) {
        if (i == e.length || k == 0) return 0;
        int skip = best(e, i + 1, busyUntil, k);
        if (e[i][0] <= busyUntil) return skip;
        return Math.max(skip, e[i][2] + best(e, i + 1, e[i][1], k - 1));
    }
}
