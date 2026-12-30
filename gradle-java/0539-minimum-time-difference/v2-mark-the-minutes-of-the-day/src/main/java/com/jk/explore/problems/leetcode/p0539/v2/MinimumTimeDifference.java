package com.jk.explore.problems.leetcode.p0539.v2;

import java.util.List;

public class MinimumTimeDifference {

    public int findMinDifference(List<String> timePoints) {
        boolean[] marked = new boolean[1440];
        for (String t : timePoints) {
            int minute = 60 * Integer.parseInt(t.substring(0, 2)) + Integer.parseInt(t.substring(3));
            if (marked[minute]) return 0;
            marked[minute] = true;
        }
        int first = -1, last = -1, best = 1440;
        for (int minute = 0; minute < 1440; minute++) {
            if (!marked[minute]) continue;
            if (first < 0) first = minute;
            else best = Math.min(best, minute - last);
            last = minute;
        }
        return Math.min(best, first + 1440 - last);
    }
}
