package com.jk.explore.problems.leetcode.p1288.v2;

import java.util.Arrays;

public class CoveredIntervals {

    public int removeCoveredIntervals(int[][] intervals) {
        int[][] sorted = intervals.clone();
        Arrays.sort(sorted, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int left = 0, end = 0;
        for (int[] interval : sorted) {
            if (interval[1] <= end) continue;
            end = interval[1];
            left++;
        }
        return left;
    }
}
